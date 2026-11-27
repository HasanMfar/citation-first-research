# Scientific & R&D Dossier Protocol

Load this reference **alongside** [deep-research.md](deep-research.md) for scientific research, R&D feasibility studies, literature/patent reviews, formulation or materials analysis, or standalone HTML/PDF reports.

The goal is **concise at the top, comprehensive underneath, and machine-verified**: an executive can act from page 1, a bench scientist can audit every equation and experiment below, and the automated auditor guarantees zero broken citations or arithmetic drift.

## 1. The 4-Wave R&D Research Protocol

Execute research in four deliberate waves rather than one broad pass. If the topic matches a specialized domain, also load the matching overlay from `references/domains/` (`chemistry-formulation.md`, `biomed-clinical.md`, or `software-systems.md`):

1. **Wave 1 — Operating Reality & Market Demand:** Establish the target region's physical environment (climate extremes, water/feedstock quality, infrastructure), named incumbent products/benchmarks, supply-chain constraints, and demand drivers.
2. **Wave 2 — Primary Technical Core:** Map the patent landscape (ID, assignee/year, mechanism, legal status if verified), peer-reviewed physical/chemical mechanisms, and binding standards/regulations. Verify **both** standard designation codes and exact titles in tool output.
3. **Wave 3 — Quantitative Design Space & Visuals:** Build a function-by-function candidate material library (choose/reject criteria), a DoE screening matrix with explicit low/high/incumbent controls, **Python-computed** stoichiometry/batch tables (`python scripts/calc_batch.py <recipe.json> --html` for formulation/wet-lab work), and **3–5 reproducible `make_figs.py` figures** (e.g., property curves with target bands, sensitivity/economics model with uncertainty band, effort-vs-defensibility matrix, phased roadmap with gates).
4. **Wave 4 — Adversarial & Failure-Mode Audit:** Run dedicated counter-queries hunting non-obvious failures: material incompatibilities (crazing, corrosion, elastomer swell), hardware/sensor fouling, biological/health hazards, regulatory bans, and IP blocks.

### Parallel 3-Agent Wave Fan-Out (For Exhaustive Dossiers)

When the platform supports sub-agents, run Waves 1, 2, and 4 in parallel to keep the main context clean and reach 60+ verified sources without context rot:

- **Agent A (Wave 1):** Local market, named incumbents, pricing/supply-chain realities, and operating environment.
- **Agent B (Wave 2):** Primary patents, peer-reviewed mechanisms, and verified standard designations + exact titles.
- **Agent C (Wave 4):** Adversarial counter-evidence, incompatibilities, health/sensor hazards, and regulatory/IP blocks.

Each sub-agent returns **only** a structured evidence ledger (`refs` + key facts + gaps)—never browsing transcripts. The main agent synthesizes Wave 3 (`calc_batch.py`, `make_figs.py`) and writes the final dossier.

## 2. Executive Pyramid + Modular Technical Structure

Lead with the decision layer, then include only the technical modules relevant to the question:

1. **Executive Summary**
   - **One-paragraph verdict:** What the system actually is, where the real technical or commercial moat sits, and the single governing constraint.
   - **Numbered findings (5–8):** Each finding states one concrete mechanism, constraint, or trade-off with its citation (`<sup class="r">[n]</sup>`).
   - **What to do first (action box):** 3–4 ordered moves (bench/measurement before scale-up).
   - **Read before quoting any number (caveats box):** List every model fit, placeholder cost, unverified market estimate, and proxy dataset up front.
2. **Modular Technical Sections** *(include what applies)*
   - **Mechanism & First Principles:** Physics, chemistry, or boundary conditions governing performance.
   - **Patent & Literature Landscape:** Side-by-side table (`Document / Author & Year | Status | Core Mechanism | Design Lesson`).
   - **Standards, Test Methods & Regulatory Frame:** Test matrix (`Property | Standard/Method | Acceptance Criterion | Why It Matters`) plus binding safety/transport/environmental rules.
   - **Design Space & DoE Matrix:** Candidate screening points with explicit control arms and a Python-verified batch/parameter sheet.
   - **Experimental Roadmap & Pass/Fail Gates:** Bench → validation → pilot phases, each ending in a binary **Gate** that stops failing paths cheaply.
   - **Risks & Failure Modes:** Likelihood, impact, and concrete mitigation or test gate.
3. **What This Draft Does *Not* Establish** *(mandatory)*
   - Enumerate every missing primary document, untested assumption, unmeasured curve, and unverified market/clinical premise.
4. **Concrete Next Steps**
   - Action table: `ID | Task | Owner | Horizon (days) | Deliverable`.
5. **Appendices**
   - **Appendix A — Quality-Flagged References:** Flag every entry as `[P]` Primary (patent, standard, regulation, peer-reviewed paper, manufacturer spec), `[S]` Secondary (review, technical reporting), `[T]` Tertiary (encyclopaedic), or `[M]` Market/Syndicated (scale only).
   - **Appendix B — Equations, Units & Model Assumptions:** Document every curve fit, unit conversion, and placeholder parameter.

## 3. R&D Verification Guardrails

- **Standard & Patent ID verification:** Every ASTM, ISO, IEC, UN, USP, or GB/T code and patent number must have **both its exact designation and exact title** verified in tool output. Never guess a standard number or construct `astm.org` / `iso.org` URLs from memory.
- **Python-verified stoichiometry & math:** Compute `wt-% ↔ vol-% ↔ g/L ↔ density` tables in Python rather than mentally, and show the governing formula (`mass = volume × density × wt-%`).
- **Proxy-data labeling:** When borrowing measurements from an adjacent domain (e.g., PV-panel soiling applied to windscreens, or *in-vitro* applied *in-vivo*), state the domain mismatch explicitly and use them only as bounds or relative rankings.

## 4. Reproducible Bundle & Automated Gate

When producing a standalone R&D report, output a self-contained folder:
- `report.html` — Print-ready A4 HTML/CSS dossier. Reuse `assets/report_base.css` (link it or inline via `build_dossier.py --standalone`) rather than rewriting CSS boilerplate from scratch.
- `refs.json` — Structured citation array (`id`, `citation`, `domain` or `url`, `doi` optional, `quality_flag`, `verification_status`).
- `make_figs.py` — Reproducible matplotlib script generating `fig/*.png`, clearly distinguishing measured literature points from fitted curves or illustrative models.
- **Modular assembly for exhaustive dossiers:** When building a comprehensive multi-section dossier (10+ sections, 3–6 figures, detailed material/patent libraries), avoid compressing the entire report into a single `write_file` call; assemble `report.html` modularly (section-by-section appends or a Python builder script) and use `scripts/build_dossier.py` to auto-generate `references.bib`, inject Appendix A (`<!-- AUTO_REFS_START -->...<!-- AUTO_REFS_END -->`), build `report_standalone.html`, and export `report.pdf`.

**Mandatory automated gate:** Run the skill's zero-dependency auditor (add `--check-links` to verify DOIs via Crossref and direct URLs online) and resolve every failure before delivering the dossier:

```bash
python scripts/build_dossier.py <dossier_dir> --render-refs --standalone --pdf
python scripts/verify_dossier.py <dossier_dir> --check-links
```
