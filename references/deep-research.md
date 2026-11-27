# Deep Research Protocol

Load this reference when the request asks for deep, thorough, or comprehensive research, compares multiple options, or requires a formal brief. For scientific/R&D dossiers, literature/patent reviews, experimental plans, or standalone HTML/PDF reports, also load [rd-dossier.md](rd-dossier.md).

## 1. Multi-route search

Do not rely on rephrasing the user's question; queries with different wording but the same vocabulary return the same pages. Pick at least **three routes** relevant to the question, run independent queries in parallel, and use the target field's own terminology:

| Route | What it reaches | Take it when |
| --- | --- | --- |
| **Official** | Docs, specs, changelogs, pricing, status pages | About a product, rule, API, or version |
| **Literature** | Peer-reviewed venues (arXiv, ACL Anthology, OpenAlex, PubMed) | Empirical claims ("does X improve Y", "how much") |
| **Repository** | Source code, issues, PRs, releases, tests | Specific behaviour, regressions, or reported bugs |
| **Practitioner** | Vendor engineering blogs, conference talks | Production practice, cost, or scale |
| **Counter** | Critiques, negative results, replications | Always run at least once on the load-bearing claim |

For empirical questions, frame at least one **Literature** query around the competing claim or rival intervention rather than only the user's framing. Prefer peer-reviewed venues over preprints when both exist, and note which version you read.

## 2. Working evidence ledger

For multi-source synthesis, keep one scratch line per claim while the source is open so URLs, dates, and quotes never blur together:

```text
claim | url | tier 1-4 | date-or-version | exact short quote
```

Drop an incomplete entry rather than finishing it from memory. If two entries conflict, record both and resolve them using the disagreement order in `SKILL.md`.

## 3. Comparisons and "current" questions

- **Comparing options:** Fix the comparison dimensions first, apply the same dimensions to every option, and use the same as-of date across all of them. A blank cell means **not established**, not "bad" — state which it is. Name the winner per dimension and the overall trade-off; never average different dimensions into a single composite score.
- **"Current", "latest", "still":** Check first-party releases or changelogs and state "as of `<date>`". A high-ranking page from years ago with no updates is not evidence about current state.

## 4. Source-type traps

| Source | Common trap |
| --- | --- |
| **Official docs** | Accurate for one version; a version selector can silently switch pages |
| **Changelog** | Shows when something shipped, not whether it still works or was later removed |
| **GitHub issue** | A reporter's claim is not the maintainer's answer; check the resolution and closing commit |
| **Stack Overflow** | The accepted answer can be outdated or wrong; check comments and newer answers |
| **Blog post / tutorial** | A snapshot of one person's setup on one date |
| **Vendor pricing page** | Region, plan tier, currency, tax, and "from" minimums all change the real price |
| **Spec or RFC** | Normative `MUST`/`SHOULD` differs from informative prose and real implementations |
| **Wikipedia** | A lead only; follow its citations and never cite it as primary |
| **AI-generated summary** | Not a source at any tier |

## 5. Delegating a branch

When a sub-question requires reading across many pages and you only need the conclusion, delegate it with a self-contained brief:

```text
Question: <one answerable question>
Where to look: <sites, repos, doc sets>
Report back: conclusion in 2-3 sentences; every source read with its date and version; what could not be established; anything contradicting the obvious answer.
Do not report browsing steps or guess URLs.
```

Treat a delegated report without sources as unverified. Accept partial reports as partial and keep final synthesis and disagreement resolution in the main context.

## 6. Post-draft adversarial check

After drafting, run **one** targeted search against the claim you would least like to be wrong about (strongest published objection, negative result, or failure report). If it overturns or qualifies your draft, update the answer before sending.

## 7. Deep report template & confidence labels

```markdown
**Answer.** <1-2 sentence conclusion with key qualifiers: version, region, as-of date>

| Claim | Source | Tier | Date / version | Confidence |
| --- | --- | --- | --- | --- |
| <one assertion per row> | <link> | 1-4 | <published or applies-to> | confirmed / corroborated / single-source / inferred |

**Evidence.** Brief quotes from load-bearing sources and where in the source they appear.

**Not established.** What could not be confirmed, and what would settle it.

**Sources read.** Only sources actually opened or directly verified.

**Seen, not read.** Promising leads from search results that were not opened (never cited in the claim table).
```

Use confidence labels consistently:

- **`confirmed`** — Tier 1 primary source, read directly, stating this explicitly.
- **`corroborated`** — Two or more *independent* sources agree (apply *Origin before corroboration* first).
- **`single-source`** — One source only, including Tier 2 official secondary sources (changelogs, release pages, vendor self-evals) unless backed by an independent source.
- **`inferred`** — Reasoned from evidence; label explicitly in prose as well as in the table.
