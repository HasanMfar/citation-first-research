# citation-first-research

A research procedure plus the analysis of where it came from. Zero external dependencies.

| File | Role |
| --- | --- |
| `SKILL.md` | The working skill. Frontmatter + core procedure (quick lookup default, deep-research and R&D handoffs), loadable as-is by any harness that reads `SKILL.md` folders. |
| `references/deep-research.md` | Progressive-disclosure protocol loaded for deep research, comparisons, and formal briefs. |
| `references/rd-dossier.md` | Progressive-disclosure protocol loaded alongside `deep-research.md` for 4-wave scientific research, parallel fan-out, R&D feasibility/formulation studies, patent reviews, and print-ready HTML/PDF dossiers. |
| `references/domains/*.md` | Optional domain overlays (`chemistry-formulation.md`, `biomed-clinical.md`, `software-systems.md`) loaded on demand. |
| `assets/report_base.css` | Reusable print-ready A4 stylesheet for standalone R&D dossiers. |
| `scripts/verify_dossier.py` | Zero-dependency Python auditor (`--check-links` optional) verifying `refs.json`, DOIs via Crossref, URLs, HTML citations, figures, limitations, and hygiene. |
| `scripts/build_dossier.py` | Zero-dependency builder exporting `references.bib`, injecting Appendix A, building `report_standalone.html`, and rendering `report.pdf`. |
| `scripts/calc_batch.py` | Zero-dependency stoichiometry & mass-balance calculator for formulation/wet-lab DoE batch sheets. |
| `evals/prompts.md` | 3-prompt regression eval suite and binary pass/fail rubric. |
| `abacus-research-pattern.md` | Why the procedure is shaped this way — the four harness mechanisms reverse-engineered from AbacusAI Bot. |

## When to use it

Load `SKILL.md` for any task where being wrong is expensive: looking something up,
comparing options, checking what is current, writing a brief or report, or anything
where the user will act on the answer.

Do not load it for a definition, an opinion, a rewrite, or a task the workspace already
answers. The skill exists to stop fabricated sources and unbounded searching, not to add
ceremony to a one-line answer.

## The rule that matters

Every load-bearing claim traces to a source that was actually received from a search
result, a fetched page or a citation block. A URL typed from memory is a bug, not a
shortcut. Everything else in `SKILL.md` — the tier ladder, the evidence ledger, the
report shape — exists to make that rule cheap to follow.

## Reusing it in your own agent

`abacus-research-pattern.md` ends with a six-point shape to copy: sources as structured
data, a bound on each tier, pricing the tiers so reading beats re-searching, sub-agents
that return conclusions, a frozen prompt prefix, and a legitimate "not established"
exit. Take those into the harness; take `SKILL.md` into the prompt.

## Provenance

Derived from reading the unpacked `@earendil-works/pi` agent bundle of AbacusAI Bot
(build `650c82d`, 2026-11-23) on this machine. The AbacusAI installation itself is
unmodified — this folder is a standalone copy, not a plugin loaded by that app.
