"""TowerGuard 3D çevrimdışı CLI analiz ve yerel REST API sunucusu."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .resilience import ScenarioConfig, TowerSite, evaluate_network


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "synthetic_5g_towers.geojson"
DEFAULT_OUTPUT = PROJECT_ROOT / "outputs"


def load_sites(path: Path = DEFAULT_INPUT) -> tuple[dict, list[TowerSite]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return raw, [TowerSite.from_feature(f) for f in raw.get("features", [])]


def main() -> None:
    parser = argparse.ArgumentParser(description="TowerGuard 3D Offline 5G Dayanıklılık Analizi")
    parser.add_argument("--budget", type=float, default=18_000_000.0)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    _raw, sites = load_sites()
    result = evaluate_network(sites, args.budget, ScenarioConfig())
    args.output_dir.mkdir(parents=True, exist_ok=True)

    (args.output_dir / "network_resilience_report.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    fields = [
        "tower_id", "name", "recommended_action", "priority_risk_score",
        "in_selected_plan", "intervention_capex_tl", "fresnel_clearance_pct",
        "multi_hazard_index", "autonomy_hours", "connected_pop",
    ]
    with (args.output_dir / "tower_priority_plan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(result["towers"])

    s = result["summary"]
    print("=" * 92)
    print(" TOWERGUARD 3D — 5G BAZ İSTASYONU AFET & 3B FRESNEL ANALİZİ (ÖRNEK / SENTETİK VERİ)")
    print("=" * 92)
    for t in result["towers"]:
        mark = "EVET" if t["in_selected_plan"] else "-"
        print(
            f"{t['tower_id']:<11} {t['name'][:38]:<40} {t['recommended_action'][:22]:<24} "
            f"{t['priority_risk_score']:>5.1f} {mark:>6}"
        )
    print("-" * 92)
    print(
        f"Bütçe: {s['total_capex_tl']:,.0f} / {s['budget_limit_tl']:,.0f} TL | "
        f"Seçilen Kule: {s['selected_sites']} | Güvenceye Alınan Nüfus: {s['protected_population']:,} kişi"
    )


if __name__ == "__main__":
    main()
