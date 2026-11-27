# citation-first-research

A lightweight, progressive-disclosure agent skill for defensible, citation-first research and scientific/R&D dossiers.

It prevents confident wrong answers built from memory, stale blog posts, or fabricated URLs by enforcing tool-verified citations, source-tier ranking, date/version checks, and explicit *"Not established"* gaps—without bloating the context window on simple lookups.

## Progressive-Disclosure Architecture

| File | Role |
| --- | --- |
| `SKILL.md` | **Core skill** (always loaded). Contract, **Quick lookup** default (2–4 searches), **Search → Fetch → Browser** ladder, source ranking, disagreement resolution, and pre-send check. |
| `references/deep-research.md` | **Deep research & comparisons** (loaded on demand). Multi-route search, evidence ledger, comparison rules, source-type traps, sub-agent delegation, post-draft adversarial check, and structured report template. |
| `references/rd-dossier.md` | **Scientific & R&D dossiers** (loaded alongside `deep-research.md`). 4-wave R&D protocol, Executive Pyramid structure, patent/standard ID verification, Python-computed stoichiometry, DoE & experimental gate templates, and print-ready HTML/PDF bundle conventions. |
| `scripts/verify_dossier.py` | **Automated audit gate** (pure Python stdlib). Verifies `refs.json` schema, HTML `<sup class="r">[n]</sup>` cross-references, image existence/size, honest-limitations presence, and zero unresolved placeholders. |
| `AGENTS.md` | Repository guide & usage rules. |
| `abacus-research-pattern.md` | Design notes on the underlying harness mechanisms (structured citations, bounded tiers, cached prefixes) that inspired the skill. |

## Quick Install

Copy or clone this folder into your agent's global skills directory (excluding any local test outputs):

```bash
# Example for Antigravity / Gemini config skills
git clone https://github.com/HasanMfar/citation-first-research.git ~/.gemini/config/skills/citation-first-research

# Or for .agents / Claude Code
git clone https://github.com/HasanMfar/citation-first-research.git ~/.agents/skills/citation-first-research
git clone https://github.com/HasanMfar/citation-first-research.git ~/.claude/skills/citation-first-research
```
