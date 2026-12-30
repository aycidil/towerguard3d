const SITES = [
  { tower_id: "SYN-TWR-01", name: "Örnek Kuzey Yamaç 5G Ana Kule (Sentetik)", freq_ghz: 28.0, link_distance_km: 2.4, dsm_obstruction_ratio: 0.14, insar_deform_mm_yr: 16.5, slope_deg: 27.0, flood_risk_index: 0.15, vs30_m_s: 240, load_kw: 6.2, battery_kwh: 140, solar_area_m2: 34, connected_pop: 28500, lon: 29.0185, lat: 41.1082 },
  { tower_id: "SYN-TWR-02", name: "Örnek Dere Yatağı Lojistik İstasyon (Sentetik)", freq_ghz: 3.5, link_distance_km: 3.1, dsm_obstruction_ratio: 0.18, insar_deform_mm_yr: 7.2, slope_deg: 6.0, flood_risk_index: 0.86, vs30_m_s: 195, load_kw: 5.8, battery_kwh: 110, solar_area_m2: 40, connected_pop: 31000, lon: 29.0212, lat: 41.1041 },
  { tower_id: "SYN-TWR-03", name: "Örnek Yüksek Plaza Çatı mmWave (Sentetik)", freq_ghz: 28.0, link_distance_km: 1.6, dsm_obstruction_ratio: 0.46, insar_deform_mm_yr: 1.8, slope_deg: 2.0, flood_risk_index: 0.10, vs30_m_s: 460, load_kw: 4.5, battery_kwh: 220, solar_area_m2: 28, connected_pop: 24000, lon: 29.0235, lat: 41.1069 },
  { tower_id: "SYN-TWR-04", name: "Örnek Merkez Fiber & Kampüs Hub (Sentetik)", freq_ghz: 3.5, link_distance_km: 1.2, dsm_obstruction_ratio: 0.05, insar_deform_mm_yr: 1.1, slope_deg: 3.0, flood_risk_index: 0.12, vs30_m_s: 540, load_kw: 7.5, battery_kwh: 620, solar_area_m2: 85, connected_pop: 45000, lon: 29.0214, lat: 41.1062 },
  { tower_id: "SYN-TWR-05", name: "Örnek Hastane Acil Haberleşme Kulesi (Sentetik)", freq_ghz: 3.5, link_distance_km: 2.0, dsm_obstruction_ratio: 0.11, insar_deform_mm_yr: 3.0, slope_deg: 8.0, flood_risk_index: 0.22, vs30_m_s: 380, load_kw: 6.4, battery_kwh: 130, solar_area_m2: 52, connected_pop: 38000, lon: 29.0195, lat: 41.1056 },
  { tower_id: "SYN-TWR-06", name: "Örnek Orman Sınırı Koridor Rölesi (Sentetik)", freq_ghz: 28.0, link_distance_km: 2.2, dsm_obstruction_ratio: 0.51, insar_deform_mm_yr: 4.2, slope_deg: 14.0, flood_risk_index: 0.18, vs30_m_s: 410, load_kw: 3.4, battery_kwh: 190, solar_area_m2: 30, connected_pop: 15500, lon: 29.0178, lat: 41.1071 },
  { tower_id: "SYN-TWR-07", name: "Örnek Doğu Sanayi 5G Özel Ağ Sahası (Sentetik)", freq_ghz: 3.5, link_distance_km: 2.7, dsm_obstruction_ratio: 0.16, insar_deform_mm_yr: 2.5, slope_deg: 4.0, flood_risk_index: 0.28, vs30_m_s: 350, load_kw: 6.8, battery_kwh: 150, solar_area_m2: 65, connected_pop: 29000, lon: 29.0260, lat: 41.1066 },
  { tower_id: "SYN-TWR-08", name: "Örnek Dolgu Zemin Sahil İstasyonu (Sentetik)", freq_ghz: 3.5, link_distance_km: 3.4, dsm_obstruction_ratio: 0.21, insar_deform_mm_yr: 19.4, slope_deg: 5.0, flood_risk_index: 0.78, vs30_m_s: 175, load_kw: 5.9, battery_kwh: 125, solar_area_m2: 38, connected_pop: 33500, lon: 29.0258, lat: 41.1040 },
  { tower_id: "SYN-TWR-09", name: "Örnek Yüksek Kule Gölgesi Mikro Hücre (Sentetik)", freq_ghz: 28.0, link_distance_km: 1.4, dsm_obstruction_ratio: 0.43, insar_deform_mm_yr: 2.1, slope_deg: 3.5, flood_risk_index: 0.16, vs30_m_s: 430, load_kw: 3.1, battery_kwh: 165, solar_area_m2: 20, connected_pop: 19200, lon: 29.0232, lat: 41.1051 },
  { tower_id: "SYN-TWR-10", name: "Örnek Otoyol Kavşağı Ulaşım Kulesi (Sentetik)", freq_ghz: 3.5, link_distance_km: 2.9, dsm_obstruction_ratio: 0.12, insar_deform_mm_yr: 3.4, slope_deg: 9.0, flood_risk_index: 0.24, vs30_m_s: 390, load_kw: 5.5, battery_kwh: 120, solar_area_m2: 48, connected_pop: 26400, lon: 29.0191, lat: 41.1039 },
  { tower_id: "SYN-TWR-11", name: "Örnek Kayalık Tepe Referans İstasyon (Sentetik)", freq_ghz: 3.5, link_distance_km: 1.9, dsm_obstruction_ratio: 0.06, insar_deform_mm_yr: 0.9, slope_deg: 11.0, flood_risk_index: 0.05, vs30_m_s: 680, load_kw: 4.8, battery_kwh: 420, solar_area_m2: 60, connected_pop: 21000, lon: 29.0246, lat: 41.1078 },
  { tower_id: "SYN-TWR-12", name: "Örnek Kampüs Güney Yedekli İstasyon (Sentetik)", freq_ghz: 3.5, link_distance_km: 1.5, dsm_obstruction_ratio: 0.08, insar_deform_mm_yr: 1.4, slope_deg: 4.5, flood_risk_index: 0.09, vs30_m_s: 590, load_kw: 4.2, battery_kwh: 380, solar_area_m2: 55, connected_pop: 18000, lon: 29.0226, lat: 41.1037 }
];

const COLORS = {
  CRITICAL_RETROFIT_NTN: "#ef4444",
  LOS_RELAY_OPTIMIZATION: "#f59e0b",
  SOLAR_BATTERY_UPGRADE: "#38bdf8",
  RESILIENT_NOMINAL: "#10b981"
};

const LABELS = {
  CRITICAL_RETROFIT_NTN: "Acil Zemin Güçlendirme + Uydu (NTN) Yedekleme",
  LOS_RELAY_OPTIMIZATION: "3B Görüş Hattı (Fresnel) Anten/Röle Optimizasyonu",
  SOLAR_BATTERY_UPGRADE: "72 Saat Kesintisiz Mini-GES + LiFePO4 Batarya Paketi",
  RESILIENT_NOMINAL: "Yüksek Dayanıklılık — Rutin Dijital İkiz İzleme"
};

let selId = "SYN-TWR-08";
let state = null;
const clamp = (v) => Math.max(0, Math.min(1, v));

function simulateOffline(budgetTl, pga, rain) {
  const towers = SITES.map((s) => {
    const fresR = 17.32 * Math.sqrt(((s.link_distance_km / 2) ** 2) / (s.freq_ghz * s.link_distance_km));
    const clearPct = Math.max(0, (1 - s.dsm_obstruction_ratio) * 100);
    const rainK = s.freq_ghz >= 20 ? 0.14 : 0.008;
    const lossDb = rainK * Math.pow(rain, 0.95) * s.link_distance_km + Math.max(0, (s.dsm_obstruction_ratio - 0.2) * 38);
    const avail = Math.max(62, Math.min(99.99, 99.99 - 0.85 * lossDb));

    const geotech = clamp((0.4 * clamp(s.insar_deform_mm_yr / 20) + 0.25 * clamp(s.slope_deg / 32) + 0.35 * clamp((600 - s.vs30_m_s) / 450)) * pga);
    const hazard = clamp(0.6 * geotech + 0.4 * s.flood_risk_index);
    const autoHrs = (s.battery_kwh * 0.9 + s.solar_area_m2 * 0.21 * 4.2 * 3) / s.load_kw;
    const engGap = clamp((72 - autoHrs) / 72);
    const losRisk = clamp((0.6 - (1 - s.dsm_obstruction_ratio)) / 0.45 + lossDb / 28);
    const popF = clamp(s.connected_pop / 45000);

    let act = "RESILIENT_NOMINAL", capex = 0, reason = "Zemin stabil, Fresnel açıklığı ve 72s enerji otonomisi güvenli.";
    if (hazard >= 0.56) {
      act = "CRITICAL_RETROFIT_NTN"; capex = 4850000;
      reason = `InSAR (${s.insar_deform_mm_yr} mm/yıl), zemin (Vs30=${s.vs30_m_s}) veya taşkın riski yüksek; temel takviyesi + NTN uydu yedekleme gerekli.`;
    } else if (s.dsm_obstruction_ratio >= 0.38 || avail < 92) {
      act = "LOS_RELAY_OPTIMIZATION"; capex = 2400000;
      reason = `3B DSM nokta bulutunda 1. Fresnel bölgesinin %${Math.round(s.dsm_obstruction_ratio * 100)}'i engelli; link erişimi %${avail.toFixed(1)}.`;
    } else if (autoHrs < 72) {
      act = "SOLAR_BATTERY_UPGRADE"; capex = Math.round((950000 + Math.max(40, (72 - autoHrs) * s.load_kw) * 9200) / 1000) * 1000;
      reason = `Şebeke kesintisi enerji otonomisi ${autoHrs.toFixed(1)} saat (hedef 72 saat); mini-GES + LiFePO4 batarya paketi önerildi.`;
    }

    const cH = 0.38 * hazard, cL = 0.27 * losRisk, cE = 0.2 * engGap, cP = 0.15 * popF;
    const raw = cH + cL + cE + cP;
    const score = act === "RESILIENT_NOMINAL" ? +(Math.min(24, 30 * raw)).toFixed(1) : +(Math.min(99, 100 * raw + (act === "CRITICAL_RETROFIT_NTN" ? 10 : 0))).toFixed(1);
    const den = Math.max(raw, 1e-6);

    return {
      ...s, fresnel_radius_m: +fresR.toFixed(2), fresnel_clearance_pct: +clearPct.toFixed(1),
      link_availability_pct: +avail.toFixed(2), multi_hazard_index: +hazard.toFixed(3),
      autonomy_hours: +autoHrs.toFixed(1), recommended_action: act, recommended_label_tr: LABELS[act],
      priority_risk_score: score, intervention_capex_tl: capex,
      protected_pop_gain: act !== "RESILIENT_NOMINAL" ? Math.round(s.connected_pop * Math.min(0.95, 0.35 + raw)) : 0,
      explanation_tr: reason,
      xai_contributions_pct: {
        geotech_flood_hazard: +((cH / den) * 100).toFixed(1),
        fresnel_los_3d: +((cL / den) * 100).toFixed(1),
        energy_autonomy_gap: +((cE / den) * 100).toFixed(1),
        population_criticality: +((cP / den) * 100).toFixed(1)
      }
    };
  }).sort((a, b) => b.priority_risk_score - a.priority_risk_score);

  const actList = towers.filter((t) => t.intervention_capex_tl > 0).sort((a, b) =>
    (b.priority_risk_score * (1 + b.connected_pop / 30000)) / Math.sqrt(b.intervention_capex_tl / 1e6) -
    (a.priority_risk_score * (1 + a.connected_pop / 30000)) / Math.sqrt(a.intervention_capex_tl / 1e6)
  );
  let spent = 0; const sel = new Set();
  for (const t of actList) { if (spent + t.intervention_capex_tl <= budgetTl) { spent += t.intervention_capex_tl; sel.add(t.tower_id); } }
  towers.forEach((t) => { t.in_selected_plan = sel.has(t.tower_id); });

  const pop = towers.filter((t) => t.in_selected_plan).reduce((a, b) => a + b.protected_pop_gain, 0);
  const bAv = towers.reduce((a, b) => a + b.link_availability_pct, 0) / towers.length;
  const aAv = towers.reduce((a, b) => a + (b.in_selected_plan && (b.recommended_action === "LOS_RELAY_OPTIMIZATION" || b.recommended_action === "CRITICAL_RETROFIT_NTN") ? 99.6 : b.link_availability_pct), 0) / towers.length;
  return { towers, summary: { total_capex_tl: spent, selected_sites: sel.size, actionable_sites: actList.length, protected_population: pop, avg_link_availability_before_pct: +bAv.toFixed(2), avg_link_availability_after_pct: +aAv.toFixed(2) } };
}

async function update() {
  const bM = parseFloat(document.getElementById("budget").value);
  document.getElementById("b-lbl").textContent = `${bM.toFixed(1).replace(".", ",")} M TL`;
  const [pga, rain] = document.getElementById("stress").value.split(",").map(Number);
  try {
    if (location.protocol.startsWith("http")) {
      const r = await fetch(`/api/network?budget=${bM * 1e6}&pga=${pga}&rain=${rain}`);
      if (r.ok) state = await r.json(); else throw new Error();
    } else throw new Error();
  } catch {
    state = simulateOffline(bM * 1e6, pga, rain);
  }
  const s = state.summary;
  document.getElementById("k-capex").textContent = `${(s.total_capex_tl / 1e6).toFixed(2)} M TL`;
  document.getElementById("k-sites").textContent = `${s.selected_sites} / ${s.actionable_sites} riskli kule güçlendirildi`;
  document.getElementById("k-pop").textContent = `+${s.protected_population.toLocaleString("tr-TR")} kişi`;
  document.getElementById("k-avail").textContent = `%${s.avg_link_availability_before_pct} → %${s.avg_link_availability_after_pct}`;
  drawMap();
  drawInspector();
}

function proj(lon, lat) {
  const nx = (lon - 29.0170) / (29.0270 - 29.0170);
  const ny = (41.1088 - lat) / (41.1088 - 41.1030);
  return [55 + nx * 690, 40 + ny * 350];
}

function drawMap() {
  const svg = document.getElementById("map");
  const hub = state.towers.find((t) => t.tower_id === "SYN-TWR-04");
  const [hx, hy] = proj(hub.lon, hub.lat);
  let out = "";
  for (const t of state.towers) {
    if (t.tower_id === "SYN-TWR-04") continue;
    const [x, y] = proj(t.lon, t.lat);
    const blocked = t.dsm_obstruction_ratio >= 0.38;
    out += `<line x1="${hx}" y1="${hy}" x2="${x}" y2="${y}" stroke="${blocked ? "#f59e0b" : "#22d3ee"}" stroke-width="${blocked ? 2.2 : 1.4}" stroke-dasharray="${blocked ? "5,4" : "none"}" opacity="0.65"/>`;
  }
  for (const t of state.towers) {
    const [x, y] = proj(t.lon, t.lat);
    const col = COLORS[t.recommended_action];
    const isSel = t.tower_id === selId;
    out += `<g style="cursor:pointer" data-id="${t.tower_id}">`;
    if (t.in_selected_plan) out += `<circle cx="${x}" cy="${y}" r="18" fill="none" stroke="#ffc900" stroke-width="2" stroke-dasharray="3,2"/>`;
    out += `<circle cx="${x}" cy="${y}" r="${isSel ? 13 : 10}" fill="${col}" stroke="${isSel ? "#fff" : "#07101f"}" stroke-width="2.5"/>`;
    out += `<text x="${x}" y="${y + 26}" text-anchor="middle" fill="#dbeafe" font-size="10.5" font-weight="700">${t.tower_id.replace("SYN-", "")}</text>`;
    out += `</g>`;
  }
  svg.innerHTML = out;
  svg.querySelectorAll("g").forEach((g) => g.addEventListener("click", () => { selId = g.getAttribute("data-id"); drawMap(); drawInspector(); }));
}

function drawInspector() {
  const t = state.towers.find((x) => x.tower_id === selId) || state.towers[0];
  document.getElementById("i-id").textContent = `${t.tower_id} • Risk Skoru: ${t.priority_risk_score} / 100`;
  document.getElementById("i-name").textContent = t.name;
  const act = document.getElementById("i-act");
  act.textContent = t.recommended_label_tr;
  act.style.color = COLORS[t.recommended_action];
  document.getElementById("i-reason").textContent = t.explanation_tr;
  document.getElementById("s-freq").textContent = `${t.freq_ghz} GHz / ${t.link_distance_km} km`;
  document.getElementById("s-fres").textContent = `%${t.fresnel_clearance_pct} (r₁=${t.fresnel_radius_m} m)`;
  document.getElementById("s-insar").textContent = `${t.insar_deform_mm_yr} mm/yıl`;
  document.getElementById("s-soil").textContent = `Vs30: ${t.vs30_m_s} m/s • Taşkın: ${t.flood_risk_index}`;
  document.getElementById("s-auto").textContent = `${t.autonomy_hours} saat (Hedef: 72s)`;
  document.getElementById("s-cost").textContent = t.intervention_capex_tl > 0 ? `${(t.intervention_capex_tl / 1e6).toFixed(2)} M TL` : "0 TL";

  const x = t.xai_contributions_pct;
  const rows = [
    ["Zemin/InSAR & Taşkın", x.geotech_flood_hazard, "#ef4444"],
    ["3B Fresnel Görüş Hattı", x.fresnel_los_3d, "#f59e0b"],
    ["72s Enerji Otonomi Açığı", x.energy_autonomy_gap, "#38bdf8"],
    ["Kapsanan Nüfus Kritiği", x.population_criticality, "#a3e635"]
  ];
  document.getElementById("xai").innerHTML = rows.map(([l, p, c]) =>
    `<div class="xrow"><span>${l}</span><div class="track"><div class="fill" style="width:${p}%;background:${c}"></div></div><strong>%${p.toFixed(0)}</strong></div>`
  ).join("");
}

document.getElementById("budget").addEventListener("input", update);
document.getElementById("stress").addEventListener("change", update);
update();
