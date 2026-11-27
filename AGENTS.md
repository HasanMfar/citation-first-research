# citation-first-research

A research procedure plus the analysis of where it came from. Five files, zero external
dependencies.

| File | Role |
| --- | --- |
| `SKILL.md` | The working skill. Frontmatter + core procedure (quick lookup default, deep-research and R&D handoffs), loadable as-is by any harness that reads `SKILL.md` folders. |
| `references/deep-research.md` | Progressive-disclosure protocol loaded for deep research, comparisons, and formal briefs. |
| `references/rd-dossier.md` | Progressive-disclosure protocol loaded alongside `deep-research.md` for 4-wave scientific research, R&D feasibility/formulation studies, patent reviews, and print-ready HTML/PDF dossiers. |
| `scripts/verify_dossier.py` | Zero-dependency Python auditor that verifies `refs.json` schema, HTML citation cross-references, figure files, limitations sections, and placeholder hygiene. |
| `abacus-research-pattern.md` | Why the procedure is shaped this way — the four harness mechanisms reverse-engineered from AbacusAI Bot. Read it when you are building your own agent, not when you are answering a question. |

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
