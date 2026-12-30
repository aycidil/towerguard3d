"""TowerGuard 3D birim ve HTTP uç nokta testleri."""

from __future__ import annotations

import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from src.cli import load_sites
from src.resilience import (
    ACT_CRITICAL_NTN,
    ACT_LOS_RELAY,
    ACT_NOMINAL,
    ACT_SOLAR_BATT,
    compute_fresnel_radius_m,
    evaluate_network,
    evaluate_tower,
)
from src.server import TowerGuardHandler


class TowerGuardTests(unittest.TestCase):
    def setUp(self) -> None:
        _, self.sites = load_sites()
        self.by_id = {s.tower_id: s for s in self.sites}

    def test_fresnel_radius_physics(self) -> None:
        r_sub6 = compute_fresnel_radius_m(3.5, 2.0)
        r_mmw = compute_fresnel_radius_m(28.0, 2.0)
        self.assertGreater(r_sub6, r_mmw)
        self.assertGreater(r_mmw, 1.5)

    def test_all_four_intervention_classes_detected(self) -> None:
        net = evaluate_network(self.sites, 18_000_000.0)
        actions = {t["recommended_action"] for t in net["towers"]}
        self.assertEqual(actions, {ACT_CRITICAL_NTN, ACT_LOS_RELAY, ACT_SOLAR_BATT, ACT_NOMINAL})

    def test_landslide_insar_site_flagged_critical(self) -> None:
        res = evaluate_tower(self.by_id["SYN-TWR-08"])
        self.assertEqual(res["recommended_action"], ACT_CRITICAL_NTN)

    def test_budget_constraint_and_http_api(self) -> None:
        srv = ThreadingHTTPServer(("127.0.0.1", 0), TowerGuardHandler)
        port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True)
        th.start()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open(f"http://127.0.0.1:{port}/api/network?budget=12000000", timeout=5) as r:
                payload = json.loads(r.read().decode("utf-8"))
                self.assertLessEqual(payload["summary"]["total_capex_tl"], 12_000_000.0)
                self.assertEqual(len(payload["towers"]), 12)
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()
