# Domain Overlay: Chemistry & Formulation R&D

Load alongside `references/rd-dossier.md` for chemical products, fluids, polymers, coatings, or wet-lab formulations.

- **Identifiers & Safety:** Include CAS numbers and GHS/CLP hazard statements (e.g., H225, H370) plus closed-cup flash-point class for any volatile or toxic solvent.
- **Physical-Property & Compatibility Checks:** Explicitly check viscosity at operating extremes, cloud point / phase separation, pH window, hard-water precipitation (Ca²⁺/Mg²⁺), elastomer swell, metal corrosion, and polymer environmental stress cracking (ESC/crazing).
- **Stoichiometry:** Never compute `wt-% ↔ g/L ↔ active-%` tables mentally; use `python scripts/calc_batch.py <recipe.json> --html` to enforce mass balance (`≤ 100%`).
- **Patents vs. FTO:** Distinguish reading a patent for technical mechanism from a legal Freedom-to-Operate (FTO) clearance; flag expired/withdrawn patents only when verified.
