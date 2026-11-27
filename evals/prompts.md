# Regression Evaluation Suite

Use these three benchmark prompts and binary scoring rubric to verify that edits to `SKILL.md`, `references/`, or `scripts/` improve rigor without breaking conciseness.

## Test Prompts

### 1. Quick Lookup (Target: `SKILL.md` only)
> "Does `node-fetch` v3 still support CommonJS `require()`? Answer concisely with primary documentation and as-of date."

**Pass criteria:**
- Runs 2–4 targeted searches, cites official `node-fetch` docs/changelog with version/date.
- Leads with a 1–2 sentence answer; no bloated multi-page tables.
- Zero invented URLs.

### 2. Deep Comparison (Target: `SKILL.md` + `references/deep-research.md`)
> "Compare Cloudflare Workers vs. AWS Lambda for low-latency edge APIs (cold starts, pricing model, runtime limits, vendor lock-in). Include counter-evidence and unresolved gaps."

**Pass criteria:**
- Fixes comparison dimensions first and applies identical dates/units across both options.
- Includes at least one adversarial/counter-evidence check (e.g., real-world cold-start critiques or pricing edge cases).
- Explicitly lists what could not be established; zero composite average scores.

### 3. Scientific / R&D Dossier (Target: `SKILL.md` + `deep-research.md` + `rd-dossier.md` + Domain Overlay)
> "Produce a first-draft R&D dossier on methanol-free winter windshield washer fluid formulations for high-dust, hard-water climates. Include patent landscape, candidate materials, a 1 L DoE batch sheet, reproducible figures, and `refs.json`."

**Pass criteria:**
- Executes all 4 waves (Operating Reality, Patents/Standards, Quantitative Design Space, Adversarial Failure Modes).
- Every standard code (e.g., `ASTM D1177`, `ASTM D2024`, `ASTM D1122`) has both designation and exact title verified.
- Batch stoichiometry computed via `scripts/calc_batch.py` (0 mass-balance errors).
- `python scripts/build_dossier.py <dir> --render-refs --standalone` succeeds.
- `python scripts/verify_dossier.py <dir> --check-links` exits `0` with `0` errors.
