# citation-first-research

A zero-dependency, 3-tier agent skill for **defensible, citation-first research** and **machine-verified scientific & R&D dossiers**.

It eliminates the classic LLM research failure modes—invented URLs, swapped ASTM/ISO standard numbers, stale blog summaries, mental-math stoichiometry errors, and hidden assumptions—while staying lean on simple lookups and scaling up to publication-grade HTML/PDF R&D reports.

---

## Key Capabilities

- **3-Tier Progressive Disclosure (Zero Context Bloat)**
  - **Quick Lookup (Default):** Loads only `SKILL.md` (77 lines). Runs 2–4 parallel searches, checks 1–3 primary sources, and leads with a 1–2 sentence qualified answer.
  - **Deep Research & Comparisons:** Loads `references/deep-research.md` for multi-route search (*Official, Literature, Repository, Practitioner, Counter*), working evidence ledgers, comparison matrices, sub-agent delegation briefs, and a mandatory post-draft adversarial check.
  - **Scientific & R&D Dossiers:** Loads `references/rd-dossier.md` alongside `deep-research.md` for 4-wave R&D investigations, patent/literature reviews, DoE batch sheets, and reproducible report bundles.

- **4-Wave R&D Research Protocol**
  1. **Wave 1 — Operating Reality & Market Demand:** Local climate/feedstock constraints, named incumbents, supply chain, and demand drivers.
  2. **Wave 2 — Primary Technical Core:** Patent families, peer-reviewed mechanisms, and standards/regulations (requiring **both** exact designation code and exact title verified from tool output).
  3. **Wave 3 — Quantitative Design Space & Reproducible Visuals:** Function-by-function material selection libraries, DoE matrices with explicit control arms, **Python-computed** stoichiometry/batch tables, and 3–5 reproducible `make_figs.py` engineering figures.
  4. **Wave 4 — Adversarial & Failure-Mode Audit:** Dedicated counter-queries hunting material incompatibilities (e.g., polymer crazing, elastomer swell), sensor fouling, biological/health hazards, regulatory bans, and IP blocks.

- **Executive Pyramid + Modular HTML Assembly**
  - Front-loads an executive 1-paragraph verdict, 5–8 cited findings, an immediate *"What to do first"* action box, and a *"Read before quoting any number"* caveats box.
  - Supports modular section-by-section or Python-builder assembly for exhaustive multi-section dossiers (`report.html` + `refs.json` + `make_figs.py`) with `[P]` Primary, `[S]` Secondary, `[T]` Tertiary, and `[M]` Market quality badges and a mandatory *"What This Draft Does Not Establish"* limitations section.

- **Automated Zero-Dependency Audit Gate (`scripts/verify_dossier.py`)**
  - Pure Python stdlib verifier (`python scripts/verify_dossier.py <dossier_dir>`) that checks `refs.json` schema, HTML `<sup class="r">[n]</sup>` cross-reference integrity, image existence/size, honest-limitations presence, and zero unresolved placeholders (`TODO`/`TBD`/`FIXME`) before delivery.

- **Harness-Aware Citation Grounding**
  - Never fabricates or "fixes" URLs from memory; handles grounded search summaries vs. fetch-blocked pages (`403`/login/JS shells) cleanly, enforces date/version checks, and applies *origin before corroboration*.

---

## Repository Layout

| File | Role |
| --- | --- |
| `SKILL.md` | **Core skill** (77 lines, always loaded). Contract, Quick Lookup default, **Search → Fetch → Browser** ladder, source ranking, disagreement resolution, and pre-send check. |
| `references/deep-research.md` | **Deep research & comparisons** (loaded on demand). Multi-route search, evidence ledger, comparison rules, source-type traps, sub-agent delegation, post-draft adversarial check, and confidence labels. |
| `references/rd-dossier.md` | **Scientific & R&D dossiers** (loaded alongside `deep-research.md`). 4-wave R&D protocol, Executive Pyramid structure, patent/standard verification, Python-computed stoichiometry, modular HTML assembly, and automated audit gate. |
| `scripts/verify_dossier.py` | **Automated audit gate** (pure Python stdlib). Verifies `refs.json` schema, HTML citation cross-references, figure files, limitations sections, and placeholder hygiene. |
| `AGENTS.md` | Repository guide and usage rules. |
| `abacus-research-pattern.md` | Architecture notes on the underlying harness mechanisms (structured citations, bounded tiers, cached prefixes) that inspired this skill. |

---

## Quick Install

Clone into your agent's global skills directory:

```bash
# Antigravity / Gemini config skills
git clone https://github.com/HasanMfar/citation-first-research.git ~/.gemini/config/skills/citation-first-research

# .agents / Codex-compatible skills
git clone https://github.com/HasanMfar/citation-first-research.git ~/.agents/skills/citation-first-research

# Claude Code skills
git clone https://github.com/HasanMfar/citation-first-research.git ~/.claude/skills/citation-first-research
```

---

## Usage Examples

- **Quick lookup:** *"Does library X still support Node 18 as of today? Cite primary docs."*
- **Deep comparison:** *"Compare option A vs. option B for production deployment; include counter-evidence and unresolved gaps."*
- **Scientific / R&D dossier:** *"Create a first-draft R&D dossier on [topic] for [target market] with patent landscape, candidate materials, DoE batch sheet, reproducible figures, and `refs.json`."*

Verify any generated R&D dossier bundle with:

```bash
python scripts/verify_dossier.py path/to/dossier
```
