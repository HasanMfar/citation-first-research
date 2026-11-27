# Scientific & R&D Dossier Protocol

Load this reference **alongside** [deep-research.md](deep-research.md) for scientific research, R&D feasibility studies, literature/patent reviews, formulation or materials analysis, or standalone HTML/PDF reports.

The goal is **concise at the top, comprehensive underneath**: an executive can act from page 1, while a bench scientist or engineer can audit every equation, standard, and experiment below.

## 1. Executive Pyramid + Modular Technical Structure

Lead with the decision layer, then include only the technical modules relevant to the question:

1. **Executive Summary**
   - **One-paragraph verdict:** What the system actually is, where the real technical or commercial moat sits, and the single governing constraint.
   - **Numbered findings (5–8):** Each finding states one concrete mechanism, constraint, or trade-off with its citation.
   - **What to do first (action box):** 3–4 ordered moves (bench/measurement before scale-up).
   - **Read before quoting any number (caveats box):** List every model fit, placeholder cost, unverified market estimate, and proxy dataset up front.
2. **Modular Technical Sections** *(include what applies)*
   - **Mechanism & First Principles:** Physics, chemistry, or boundary conditions governing performance (not just a list of ingredients).
   - **Patent & Literature Landscape:** Side-by-side table (`Document / Author & Year | Status (active/expired/withdrawn) | Core Mechanism | Design Lesson`).
   - **Standards, Test Methods & Regulatory Frame:** Test matrix (`Property | Standard/Method | Acceptance Criterion | Why It Matters`) plus binding safety/transport/environmental rules.
   - **Design Space & DoE Matrix:** Candidate screening points with explicit control arms (low-dose, high-dose, incumbent benchmark) and a reproducible batch/parameter sheet.
   - **Experimental Roadmap & Pass/Fail Gates:** Bench → validation → pilot phases, each ending in a binary **Gate** that can stop the project cheaply.
   - **Risks & Failure Modes:** Likelihood, impact, and concrete mitigation or test gate.
3. **What This Draft Does *Not* Establish** *(mandatory)*
   - Enumerate every missing primary document, untested assumption, unmeasured curve, and unverified market/clinical premise.
4. **Concrete Next Steps**
   - Action table: `ID | Task | Owner | Horizon (days) | Deliverable`.
5. **Appendices**
   - **Appendix A — Quality-Flagged References:** Flag every entry as `[P]` Primary (patent, standard, regulation, peer-reviewed paper, manufacturer spec), `[S]` Secondary (review, technical reporting), `[T]` Tertiary (encyclopaedic), or `[M]` Market/Syndicated (scale only, not independently verified).
   - **Appendix B — Equations, Units & Model Assumptions:** Document every curve fit, unit conversion, and placeholder parameter.

## 2. R&D Verification Guardrails

Apply these checks on top of `SKILL.md` and `deep-research.md` before finalizing:

- **Standard & Patent ID verification:** Every ASTM, ISO, IEC, UN, USP, or GB/T code and every patent number must have **both its exact designation and its exact title** verified in tool output from this session. Never guess a standard number or construct `astm.org` / `iso.org` URLs from memory.
- **Arithmetic & Stoichiometry check:** Explicitly verify `wt-% ↔ vol-% ↔ g/L ↔ density` conversions and show the math (`mass = volume × density × wt-%`). Mark any unmeasured liquidus/viscosity fit or placeholder cost as a model estimate.
- **Proxy-data labeling:** When borrowing measurements from an adjacent domain (e.g., PV-panel dust soiling applied to windscreens, or *in-vitro* data applied *in-vivo*), state the domain mismatch explicitly and use the numbers only as an upper/lower bound or relative ranking.

## 3. Reproducible Deliverable Bundle (When Generating Standalone Reports)

When asked for a formal report, PDF, or reproducible research package, output a self-contained bundle rather than an isolated prose dump:

- `report.html` — Print-ready A4 HTML/CSS dossier.
- `refs.json` — Structured reference ledger (`id`, `title`, `url`, `date`, `quality_flag` `[P/S/T/M]`, `read_status`).
- `make_figs.py` *(when plots are needed)* — Reproducible script generating `fig/*.png`, clearly distinguishing measured literature points from fitted curves or illustrative models.

**Print-ready HTML/CSS conventions:**
- Set `@page { size: A4; margin: 18mm 17mm; }`, `page-break-after: avoid` on headings, and `page-break-inside: avoid` on tables/figures/callout boxes.
- Use distinct callout boxes (`.warn` for caveats/traps, `.good` for action plans, `.info` for design consequences) and color-coded `[P]` / `[S]` / `[T]` / `[M]` badges in Appendix A so a reviewer can audit source quality at a glance.
