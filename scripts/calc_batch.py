"""Formulation & stoichiometry batch calculator (pure Python stdlib).

Validates mass balance (sum of wt-% <= 100%) and computes exact grams per batch
(accounting for active-% pastes/solutions) so mental-math errors cannot enter
an R&D dossier.

Input JSON format:
[
  {
    "id": "F3",
    "name": "Highland Winter EG+EtOH",
    "volume_l": 1.0,
    "density_g_ml": 1.02,
    "ingredients": [
      {"name": "Ethylene Glycol", "wt_pct": 30.0},
      {"name": "Ethanol", "wt_pct": 5.0, "density_g_ml": 0.789},
      {"name": "APG (50% paste)", "wt_pct": 0.20, "active_pct": 50.0}
    ]
  }
]

Usage:
    python scripts/calc_batch.py <recipe.json> [--html]
"""

import argparse
import html as html_lib
import json
import sys
from pathlib import Path


def compute_batches(recipes: list[dict]) -> tuple[list[dict], list[str]]:
    """Validate and compute exact ingredient masses and water balance."""
    results: list[dict] = []
    errors: list[str] = []

    for rec in recipes:
        fid = str(rec.get("id", "?"))
        name = str(rec.get("name", ""))
        vol_l = float(rec.get("volume_l", 1.0))
        density = float(rec.get("density_g_ml", 1.0))
        total_mass_g = vol_l * 1000.0 * density

        sum_wt_pct = 0.0
        sum_as_supplied_g = 0.0
        rows = []

        for ing in rec.get("ingredients", []):
            ing_name = str(ing["name"])
            wt_pct = float(ing["wt_pct"])
            active_pct = float(ing.get("active_pct", 100.0))
            if wt_pct < 0 or active_pct <= 0 or active_pct > 100:
                errors.append(f"{fid}/{ing_name}: invalid wt_pct={wt_pct} or active_pct={active_pct}")
                continue
            as_supplied_wt_pct = wt_pct / (active_pct / 100.0)
            sum_wt_pct += as_supplied_wt_pct
            mass_g = total_mass_g * (as_supplied_wt_pct / 100.0)
            sum_as_supplied_g += mass_g
            vol_ml = mass_g / float(ing["density_g_ml"]) if "density_g_ml" in ing else None
            rows.append({
                "name": ing_name,
                "active_wt_pct": wt_pct,
                "active_pct": active_pct,
                "mass_g": mass_g,
                "vol_ml": vol_ml,
            })

        if sum_wt_pct > 100.0001:
            errors.append(f"{fid} ({name}): sum of as-supplied wt-% exceeds 100% ({sum_wt_pct:.2f}%)")

        balance_g = max(0.0, total_mass_g - sum_as_supplied_g)
        results.append({
            "id": fid,
            "name": name,
            "volume_l": vol_l,
            "density_g_ml": density,
            "total_mass_g": total_mass_g,
            "balance_water_g": balance_g,
            "ingredients": rows,
        })

    return results, errors


def render_text(results: list[dict]) -> str:
    lines: list[str] = []
    for r in results:
        lines.append(
            f"=== {r['id']}: {r['name']} ({r['volume_l']} L @ {r['density_g_ml']} g/mL = {r['total_mass_g']:.1f} g) ==="
        )
        for ing in r["ingredients"]:
            vol_str = f" (~{ing['vol_ml']:.1f} mL)" if ing["vol_ml"] is not None else ""
            act_str = f" [from {ing['active_pct']:.0f}% active]" if ing["active_pct"] < 100 else ""
            lines.append(f"  - {ing['name']}: {ing['active_wt_pct']:.2f} wt-% -> {ing['mass_g']:.2f} g{vol_str}{act_str}")
        lines.append(f"  - DI Water (balance): {r['balance_water_g']:.2f} g")
    return "\n".join(lines)


def render_html(results: list[dict]) -> str:
    lines = [
        "<table>",
        "  <tr><th>ID</th><th>Formulation</th><th>Ingredient</th><th class=\"n\">Active wt-%</th><th class=\"n\">Mass (g)</th><th class=\"n\">Est. Vol (mL)</th></tr>",
    ]
    for r in results:
        for idx, ing in enumerate(r["ingredients"]):
            fid_cell = html_lib.escape(r["id"]) if idx == 0 else ""
            name_cell = html_lib.escape(r["name"]) if idx == 0 else ""
            vol_cell = f"{ing['vol_ml']:.1f}" if ing["vol_ml"] is not None else "—"
            lines.append(
                f"  <tr><td class=\"c\">{fid_cell}</td><td>{name_cell}</td>"
                f"<td>{html_lib.escape(ing['name'])}</td>"
                f"<td class=\"n\">{ing['active_wt_pct']:.2f}%</td>"
                f"<td class=\"n\">{ing['mass_g']:.2f}</td>"
                f"<td class=\"n\">{vol_cell}</td></tr>"
            )
        lines.append(
            f"  <tr><td></td><td></td><td><i>DI Water (balance to {r['total_mass_g']:.0f} g)</i></td>"
            f"<td class=\"n\">bal.</td><td class=\"n\">{r['balance_water_g']:.2f}</td><td class=\"n\">—</td></tr>"
        )
    lines.append("</table>")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate mass balance and compute batch sheets.")
    parser.add_argument("recipe_json", help="Path to JSON file containing formulation list")
    parser.add_argument("--html", action="store_true", help="Output ready-to-paste HTML table")
    args = parser.parse_args()

    recipes = json.loads(Path(args.recipe_json).read_text(encoding="utf-8-sig"))
    results, errors = compute_batches(recipes)
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print(render_html(results) if args.html else render_text(results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
