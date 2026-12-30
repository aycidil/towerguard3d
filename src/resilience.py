"""TowerGuard 3D fiziksel 3B Fresnel görüş hattı, afet riski ve 72 saat enerji otonomisi motoru.

Bilimsel ve Uluslararası Standart Referansları:
- ITU-R Recommendation P.838-3: Yağış kaynaklı özgül zayıflama modeli (γ_R = k * R^α; 28 GHz yatay polarizasyonda k_H = 0.2051, α_H = 0.9679).
- ITU-R Recommendation P.530-18: Karasal görüş hattı (LoS) sistemlerinde 1. Fresnel bölgesi %60 açıklık kriteri.
- Aslan, G., Çakır, Z. vd. (2018/2019, Remote Sensing): İstanbul kentsel alanlarında Sentinel-1 PS-InSAR zaman serisiyle ölçülen 10–15+ mm/yıl zemin çökme/oturma hızları.
- AFAD & TBDY-2018 (Türkiye Bina Deprem Yönetmeliği): Vs30 kayma dalgası hızına dayalı yerel zemin sınıfları (ZE < 180 m/s, ZD 180–360 m/s).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, List


ACT_CRITICAL_NTN = "CRITICAL_RETROFIT_NTN"
ACT_LOS_RELAY = "LOS_RELAY_OPTIMIZATION"
ACT_SOLAR_BATT = "SOLAR_BATTERY_UPGRADE"
ACT_NOMINAL = "RESILIENT_NOMINAL"

ACTION_LABELS_TR: Dict[str, str] = {
    ACT_CRITICAL_NTN: "Acil Zemin Güçlendirme + Uydu (NTN) Yedekleme",
    ACT_LOS_RELAY: "3B Görüş Hattı (Fresnel) Anten/Röle Optimizasyonu",
    ACT_SOLAR_BATT: "72 Saat Kesintisiz Mini-GES + LiFePO4 Batarya Paketi",
    ACT_NOMINAL: "Yüksek Dayanıklılık — Rutin Dijital İkiz İzleme",
}


@dataclass(frozen=True)
class ScenarioConfig:
    target_autonomy_hours: float = 72.0
    seismic_pga_multiplier: float = 1.0
    rain_rate_mm_hr: float = 25.0


@dataclass(frozen=True)
class TowerSite:
    tower_id: str
    name: str
    site_type: str
    freq_ghz: float
    link_distance_km: float
    dsm_obstruction_ratio: float
    insar_deform_mm_yr: float
    slope_deg: float
    flood_risk_index: float
    vs30_m_s: float
    load_kw: float
    battery_kwh: float
    solar_area_m2: float
    connected_pop: int
    target_hub: str
    lon: float
    lat: float
    is_synthetic: bool = True

    @classmethod
    def from_feature(cls, feat: Dict[str, Any]) -> "TowerSite":
        p = feat["properties"]
        lon, lat = feat["geometry"]["coordinates"]
        return cls(
            tower_id=str(p["tower_id"]),
            name=str(p["name"]),
            site_type=str(p["site_type"]),
            freq_ghz=float(p["freq_ghz"]),
            link_distance_km=float(p["link_distance_km"]),
            dsm_obstruction_ratio=float(p["dsm_obstruction_ratio"]),
            insar_deform_mm_yr=float(p["insar_deform_mm_yr"]),
            slope_deg=float(p["slope_deg"]),
            flood_risk_index=float(p["flood_risk_index"]),
            vs30_m_s=float(p["vs30_m_s"]),
            load_kw=float(p["load_kw"]),
            battery_kwh=float(p["battery_kwh"]),
            solar_area_m2=float(p["solar_area_m2"]),
            connected_pop=int(p["connected_pop"]),
            target_hub=str(p["target_hub"]),
            lon=float(lon),
            lat=float(lat),
            is_synthetic=bool(p.get("is_synthetic", True)),
        )


def _clamp01(v: float) -> float:
    return max(0.0, min(1.0, v))


def compute_fresnel_radius_m(freq_ghz: float, distance_km: float) -> float:
    """Link orta noktasındaki 1. Fresnel bölgesi yarıçapını (metre) hesaplar."""
    if freq_ghz <= 0 or distance_km <= 0:
        return 0.0
    d1 = distance_km / 2.0
    d2 = distance_km / 2.0
    return 17.32 * math.sqrt((d1 * d2) / (freq_ghz * distance_km))


def evaluate_tower(site: TowerSite, cfg: ScenarioConfig | None = None) -> Dict[str, Any]:
    c = cfg or ScenarioConfig()

    # 1. 3B Fresnel Görüş Hattı (ITU-R P.530) ve ITU-R P.838-3 Yağış Zayıflaması (γ_R = k * R^α)
    fresnel_r_m = compute_fresnel_radius_m(site.freq_ghz, site.link_distance_km)
    clearance_pct = max(0.0, (1.0 - site.dsm_obstruction_ratio) * 100.0)
    if site.freq_ghz >= 20.0:
        # ITU-R P.838-3 @ 28 GHz yatay polarizasyon katsayıları
        rain_k, rain_alpha = 0.2051, 0.9679
    else:
        # 3.5 GHz Sub-6 bandında yağış zayıflaması ihmal edilebilir düzeydedir
        rain_k, rain_alpha = 0.0005, 0.9500
    rain_loss_db = rain_k * (c.rain_rate_mm_hr ** rain_alpha) * site.link_distance_km
    obstruction_loss_db = max(0.0, (site.dsm_obstruction_ratio - 0.20) * 38.0)
    total_excess_loss_db = rain_loss_db + obstruction_loss_db
    link_availability_pct = max(62.0, min(99.99, 99.99 - 0.85 * total_excess_loss_db))

    # 2. Çoklu Afet Geomatik Risk İndeksi (InSAR + Eğim + Taşkın + Vs30 Zemin)
    s_insar = _clamp01(site.insar_deform_mm_yr / 20.0)
    s_slope = _clamp01(site.slope_deg / 32.0)
    s_soil = _clamp01((600.0 - site.vs30_m_s) / 450.0)
    geotech_hazard = _clamp01(
        (0.40 * s_insar + 0.25 * s_slope + 0.35 * s_soil) * c.seismic_pga_multiplier
    )
    multi_hazard_index = _clamp01(0.60 * geotech_hazard + 0.40 * site.flood_risk_index)

    # 3. 72 Saat Afet Enerji Otonomisi (Batarya + Mini-GES günlük katkı)
    daily_pv_kwh = site.solar_area_m2 * 0.21 * 4.2
    effective_3day_energy_kwh = site.battery_kwh * 0.90 + daily_pv_kwh * 3.0
    autonomy_hours = effective_3day_energy_kwh / max(site.load_kw, 0.5)
    energy_deficit_ratio = _clamp01((c.target_autonomy_hours - autonomy_hours) / c.target_autonomy_hours)

    # 4. Açıklanabilir Karar Sınıfı & Müdahale CAPEX (Örnek/Sentetik TL)
    los_risk = _clamp01((0.60 - (1.0 - site.dsm_obstruction_ratio)) / 0.45 + total_excess_loss_db / 28.0)
    pop_factor = _clamp01(site.connected_pop / 45000.0)

    if multi_hazard_index >= 0.56:
        action = ACT_CRITICAL_NTN
        capex_tl = 4_850_000.0
        reason = (
            f"Sentinel-1 InSAR ({site.insar_deform_mm_yr:.1f} mm/yıl), zemin (Vs30={site.vs30_m_s:.0f} m/s) "
            f"veya taşkın ({site.flood_risk_index:.2f}) riski kritik eşiği aşıyor; temel güçlendirme + uydu (NTN) yedekleme zorunlu."
        )
    elif site.dsm_obstruction_ratio >= 0.38 or link_availability_pct < 92.0:
        action = ACT_LOS_RELAY
        capex_tl = 2_400_000.0
        reason = (
            f"3B DSM nokta bulutunda 1. Fresnel bölgesinin %{site.dsm_obstruction_ratio * 100:.0f}'i bina/ağaç engelli; "
            f"{site.freq_ghz:.1f} GHz link erişilebilirliği %{link_availability_pct:.1f}'e düşüyor. Pasif röle/anten yükseltme önerildi."
        )
    elif autonomy_hours < c.target_autonomy_hours:
        action = ACT_SOLAR_BATT
        deficit_kwh = max(40.0, (c.target_autonomy_hours - autonomy_hours) * site.load_kw)
        capex_tl = round(950_000.0 + deficit_kwh * 9_200.0, -3)
        reason = (
            f"Afet şebeke kesintisinde mevcut enerji otonomisi {autonomy_hours:.1f} saat (hedef 72 saat). "
            "Kule sahasına mini-GES + LiFePO4 batarya paketi önerildi."
        )
    else:
        action = ACT_NOMINAL
        capex_tl = 0.0
        reason = (
            f"Zemin stabil, 1. Fresnel açıklığı %{clearance_pct:.0f} ve enerji otonomisi "
            f"{autonomy_hours:.1f} saat ile 72 saat hedefinin üzerinde."
        )

    c_haz = 0.38 * multi_hazard_index
    c_los = 0.27 * los_risk
    c_eng = 0.20 * energy_deficit_ratio
    c_pop = 0.15 * pop_factor
    raw = c_haz + c_los + c_eng + c_pop
    risk_score = round(min(99.0, 100.0 * raw + (10.0 if action == ACT_CRITICAL_NTN else 0.0)), 1)
    if action == ACT_NOMINAL:
        risk_score = round(min(24.0, 30.0 * raw), 1)

    den = max(raw, 1e-6)
    xai = {
        "geotech_flood_hazard": round((c_haz / den) * 100.0, 1),
        "fresnel_los_3d": round((c_los / den) * 100.0, 1),
        "energy_autonomy_gap": round((c_eng / den) * 100.0, 1),
        "population_criticality": round((c_pop / den) * 100.0, 1),
    }

    protected_pop_gain = int(site.connected_pop * min(0.95, 0.35 + raw)) if action != ACT_NOMINAL else 0

    return {
        "tower_id": site.tower_id,
        "name": site.name,
        "site_type": site.site_type,
        "is_synthetic": site.is_synthetic,
        "lon": site.lon,
        "lat": site.lat,
        "target_hub": site.target_hub,
        "freq_ghz": site.freq_ghz,
        "link_distance_km": site.link_distance_km,
        "fresnel_radius_m": round(fresnel_r_m, 2),
        "fresnel_clearance_pct": round(clearance_pct, 1),
        "dsm_obstruction_ratio": site.dsm_obstruction_ratio,
        "link_availability_pct": round(link_availability_pct, 2),
        "insar_deform_mm_yr": site.insar_deform_mm_yr,
        "flood_risk_index": site.flood_risk_index,
        "vs30_m_s": site.vs30_m_s,
        "multi_hazard_index": round(multi_hazard_index, 3),
        "autonomy_hours": round(autonomy_hours, 1),
        "connected_pop": site.connected_pop,
        "recommended_action": action,
        "recommended_label_tr": ACTION_LABELS_TR[action],
        "priority_risk_score": risk_score,
        "intervention_capex_tl": capex_tl,
        "protected_pop_gain": protected_pop_gain,
        "xai_contributions_pct": xai,
        "explanation_tr": reason,
    }


def evaluate_network(sites: List[TowerSite], budget_tl: float, cfg: ScenarioConfig | None = None) -> Dict[str, Any]:
    evaluated = [evaluate_tower(s, cfg) for s in sites]
    evaluated.sort(key=lambda x: x["priority_risk_score"], reverse=True)

    actionable = [e for e in evaluated if e["recommended_action"] != ACT_NOMINAL and e["intervention_capex_tl"] > 0]
    ranked_eff = sorted(
        actionable,
        key=lambda e: (e["priority_risk_score"] * (1.0 + e["connected_pop"] / 30000.0))
        / ((e["intervention_capex_tl"] / 1_000_000.0) ** 0.5),
        reverse=True,
    )

    spent = 0.0
    selected_ids = set()
    for item in ranked_eff:
        if spent + item["intervention_capex_tl"] <= budget_tl:
            spent += item["intervention_capex_tl"]
            selected_ids.add(item["tower_id"])

    for e in evaluated:
        e["in_selected_plan"] = e["tower_id"] in selected_ids

    protected_pop = sum(e["protected_pop_gain"] for e in evaluated if e["in_selected_plan"])
    avg_avail_before = sum(e["link_availability_pct"] for e in evaluated) / max(len(evaluated), 1)
    avg_avail_after = sum(
        99.6 if (e["in_selected_plan"] and e["recommended_action"] in (ACT_LOS_RELAY, ACT_CRITICAL_NTN))
        else e["link_availability_pct"]
        for e in evaluated
    ) / max(len(evaluated), 1)

    return {
        "is_synthetic": True,
        "summary": {
            "budget_limit_tl": round(budget_tl, 0),
            "total_capex_tl": round(spent, 0),
            "selected_sites": len(selected_ids),
            "actionable_sites": len(actionable),
            "protected_population": protected_pop,
            "avg_link_availability_before_pct": round(avg_avail_before, 2),
            "avg_link_availability_after_pct": round(avg_avail_after, 2),
            "selected_tower_ids": sorted(selected_ids),
        },
        "towers": evaluated,
    }
