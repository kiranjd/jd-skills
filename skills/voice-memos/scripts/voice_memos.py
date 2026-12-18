#!/usr/bin/env python3
"""Read-only CLI to list, wait for, pull, and transcribe macOS Apple Voice Memos."""
import argparse
import datetime as dt
import json
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time

VM_DIR = pathlib.Path.home() / "Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings"
DB_NAME = "CloudRecordings.db"
CORE_DATA_EPOCH = 978307200  # 2001-01-01T00:00:00Z
WHISPER = pathlib.Path.home() / ".local/bin/whisper"


def query_recordings(include_trashed: bool = False):
    db_src = VM_DIR / DB_NAME
    if not db_src.exists():
        sys.exit(f"Voice Memos database not found at {db_src}")

    # Copy db + wal + shm to a temp dir so WAL changes are immediately visible and Voice Memos is never locked
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        for suffix in ("", "-wal", "-shm"):
            src = VM_DIR / f"{DB_NAME}{suffix}"
            if src.exists():
                shutil.copy2(src, tmp_dir / src.name)
        conn = sqlite3.connect(str(tmp_dir / DB_NAME))
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT Z_PK, ZCUSTOMLABEL, ZCUSTOMLABELFORSORTING, ZPATH, ZDURATION, ZDATE, ZEVICTIONDATE, ZFLAGS
            FROM ZCLOUDRECORDING
            ORDER BY ZDATE DESC
            """
        ).fetchall()
        conn.close()

    items = []
    for r in rows:
        evicted = r["ZEVICTIONDATE"] is not None
        if evicted and not include_trashed:
            continue
        ts = (r["ZDATE"] or 0) + CORE_DATA_EPOCH
        recorded_at = dt.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
        label = (r["ZCUSTOMLABEL"] or r["ZCUSTOMLABELFORSORTING"] or "(untitled)").strip()
        rel_path = r["ZPATH"]
        full_path = (VM_DIR / rel_path) if rel_path else None
        exists = bool(full_path and full_path.exists())
        size = full_path.stat().st_size if exists else 0
        dur = float(r["ZDURATION"] or 0.0)
        if evicted:
            status = "trashed"
        elif not rel_path or dur <= 0.1 or not exists:
            status = "recording_or_pending"
        else:
            status = "ready"
        items.append({
            "id": r["Z_PK"],
            "label": label,
            "date": recorded_at,
            "epoch": ts,
            "duration_sec": round(dur, 2),
            "size_bytes": size,
            "path": str(full_path) if full_path else None,
            "status": status,
        })
    return items


def fmt_dur(sec: float) -> str:
    s = int(round(sec))
    return f"{s // 60}:{s % 60:02d}"


def wait_until_stable(path: pathlib.Path, timeout: float = 15.0):
    deadline = time.time() + timeout
    prev = -1
    while time.time() < deadline:
        if path.exists():
            sz = path.stat().st_size
            if sz > 0 and sz == prev:
                return sz
            prev = sz
        time.sleep(0.5)
    return path.stat().st_size if path.exists() else 0


def cmd_list(args):
    items = query_recordings(include_trashed=args.all)[: args.limit]
    if args.json:
        print(json.dumps(items, indent=2))
        return
    if not items:
        print("No Voice Memos found.")
        return
    print(f"{'ID':>4}  {'Date':19}  {'Dur':>5}  {'Size':>8}  {'Status':20}  Label")
    print("-" * 82)
    for it in items:
        sz = f"{it['size_bytes']/1024:.0f} KB" if it["size_bytes"] < 1024 * 1024 else f"{it['size_bytes']/(1024*1024):.1f} MB"
        print(f"{it['id']:>4}  {it['date']:19}  {fmt_dur(it['duration_sec']):>5}  {sz:>8}  {it['status']:20}  {it['label']}")


def pick_recording(args):
    items = query_recordings(include_trashed=False)
    ready = [x for x in items if x["status"] == "ready"]
    if args.id is not None:
        matches = [x for x in ready if x["id"] == args.id]
        return matches[0] if matches else None
    if args.match:
        q = args.match.lower()
        matches = [x for x in ready if q in x["label"].lower() or (x["path"] and q in x["path"].lower())]
        return matches[0] if matches else None
    if args.since_epoch:
        ready = [x for x in ready if x["epoch"] >= args.since_epoch]
    return ready[0] if ready else None


def cmd_pull(args):
    rec = pick_recording(args)
    if args.wait:
        # If waiting for an active recording to finish (or a brand-new recording), poll until a ready memo stabilizes
        print("Waiting for Voice Memos recording to finish and flush to disk...", file=sys.stderr)
        deadline = time.time() + args.timeout
        initial_latest_id = rec["id"] if (rec and args.new_only) else None
        while time.time() < deadline:
            items = query_recordings(include_trashed=False)
            pending = [x for x in items if x["status"] == "recording_or_pending"]
            cand = pick_recording(args)
            if cand and not pending and (initial_latest_id is None or cand["id"] != initial_latest_id):
                rec = cand
                break
            time.sleep(1.0)
    if not rec or not rec["path"]:
        sys.exit("No matching ready Voice Memo found.")

    src = pathlib.Path(rec["path"])
    wait_until_stable(src)
    dest = pathlib.Path(args.to).expanduser().resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)
    out = {**rec, "copied_to": str(dest)}
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"Pulled Voice Memo #{rec['id']} ({rec['label']}, {fmt_dur(rec['duration_sec'])}, {rec['date']})")
        print(f"  From: {src}")
        print(f"  To:   {dest}")


def cmd_transcribe(args):
    audio = pathlib.Path(args.audio).expanduser().resolve()
    if not audio.exists():
        sys.exit(f"Audio file not found: {audio}")
    if not WHISPER.exists():
        sys.exit(f"Whisper CLI not found at {WHISPER}")
    out_dir = pathlib.Path(args.out_dir).expanduser().resolve() if args.out_dir else audio.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(WHISPER), str(audio),
        "--model", args.model,
        "--language", "en",
        "--word_timestamps", "True",
        "--output_format", "json",
        "--output_dir", str(out_dir),
    ]
    subprocess.run(cmd, check=True)
    json_path = out_dir / f"{audio.stem}.json"
    print(f"Wrote transcript JSON: {json_path}")


def main():
    p = argparse.ArgumentParser(description="Pull and transcribe macOS Apple Voice Memos.")
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("list", help="List recent Voice Memos")
    pl.add_argument("--limit", type=int, default=10)
    pl.add_argument("--all", action="store_true", help="Include trashed/evicted recordings")
    pl.add_argument("--json", action="store_true")
    pl.set_defaults(func=cmd_list)

    pp = sub.add_parser("pull", help="Copy a Voice Memo .m4a to a target path")
    pp.add_argument("--latest", action="store_true", default=True)
    pp.add_argument("--id", type=int, default=None, help="Exact Z_PK ID from list")
    pp.add_argument("--match", type=str, default=None, help="Substring match on title or filename")
    pp.add_argument("--since-epoch", type=float, default=None)
    pp.add_argument("--wait", action="store_true", help="Wait for an in-progress recording to finish")
    pp.add_argument("--new-only", action="store_true", help="With --wait, wait for a recording newer than the current latest")
    pp.add_argument("--timeout", type=float, default=300.0)
    pp.add_argument("--to", required=True, help="Destination .m4a path")
    pp.add_argument("--json", action="store_true")
    pp.set_defaults(func=cmd_pull)

    pt = sub.add_parser("transcribe", help="Transcribe an audio file with local Whisper (word timestamps)")
    pt.add_argument("audio")
    pt.add_argument("--model", default="base.en")
    pt.add_argument("--out-dir", default=None)
    pt.set_defaults(func=cmd_transcribe)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
