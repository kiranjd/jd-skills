# Low-KD Opportunity Research (Danny Postma Method)

Find and rank SEO-led product opportunities from search demand (research & shortlisting only; building/backlinks are out of scope). Read [playbook-and-pitfalls.md](playbook-and-pitfalls.md) before querying Monid or running B2B/SERP checks; source thread is in [postma-thread.md](postma-thread.md).

## Qualification Bar

A **main keyword** qualifies when all four hold:
- **KD < 20** on Ahrefs scale (`< 10` = minimal backlinks needed).
- **Volume > 500/mo** in one country (`>= 1,500` worldwide; **B2B mode: >= 50/mo** with high CPC — see [playbook-and-pitfalls.md](playbook-and-pitfalls.md)).
- **Many child keywords** that map to real subpages (styles, use cases, locations, comparisons) for a free-first tool, gallery, generator, or calculator.
- **Beatable SERP** (forums, thin pages, or low-DR sites in top 10 — check finalists only).

## Procedure

1. **Frame the market.** Draft 8–20 buyer-side and user-side seed nouns from what the product can deliver free on a page. Pick target country (+ worldwide if non-local).
2. **State cost estimate & balance.** Check `monid balance`, follow cheapest-first source order (OpenSEO → DataForSEO Labs → Ahrefs `overview` confirm only → cheap SERP), and confirm spend before running.
3. **Cheap sweep.** Pull DataForSEO `/labs/keyword-suggestions` and `/labs/related-keywords` (one seed per call, `monid inspect` first, save raw JSON via `-o`).
4. **Filter & cluster.** Keep KD < 20 + volume bar (plus clearly labeled near-misses). Cluster rows by `(volume, CPC, trend)` before counting children so synonyms don't inflate counts ~3×.
5. **Confirm finalists on Ahrefs.** Verify top 5–8 on Ahrefs `overview` ($0.027/kw) or free KD checker — never pick a final keyword on DataForSEO KD alone.
6. **SERP + `$0` demand sanity check.** Check top 3 SERPs (`$0.001–$0.002/call`) and optionally run 2–3 `$0` checks via [social-research.md](social-research.md) (Reddit/YouTube buyer pain).
7. **Map to a product.** For each finalist specify: free on-page asset, paid unlock/lead path, subpage template, and fit to the owning business (feeder, adjacent, unrelated).

## Output

- Table per finalist: head keyword, country, volume, KD + scale/source, child count + child volume, CPC/intent, SERP note, free/paid/subpage sketch, fit.
- One clear recommended keyword with rationale, plus 1-line rejection reasons for dropped seeds.
- Separate measured vs. inferred figures, name each KD scale, and report actual Monid spend (`cost.value`).
