# TowerGuard 3D — 5G/6G Baz İstasyonu Afet Dayanıklılık ve 3B Görüş Hattı Dijital İkizi

[![TowerGuard 3D CI](https://github.com/aycidil/towerguard3d/actions/workflows/ci.yml/badge.svg)](https://github.com/aycidil/towerguard3d/actions/workflows/ci.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B%20(Stdlib%20Only)-3776AB?logo=python&logoColor=white)
![Offline Ready](https://img.shields.io/badge/Offline%20Demo-%25100%20Yerel%20%2F%20API%20Anahtars%C4%B1z-10b981)
![Tema](https://img.shields.io/badge/Tema-Yeni%20Nesil%20Haberle%C5%9Fme%20ve%20A%C4%9F%20Teknolojileri-ffc900)

**Turkcell Yarının Teknoloji Liderleri Yarışması (2026–2027) Proje ve MVP Deposu**  
**Proje Ekibi:** Aziz Er *(Proje Sorumlusu)*, Ayça İdil Özbek, Sude Şuara Karakuş *(İTÜ Geomatik Mühendisliği)*

![TowerGuard 3D 5G Afet ve Fresnel Dijital İkiz Arayüzü](docs/assets/dashboard_preview.svg)

---

## Proje Özeti

Deprem, şiddetli yağış/taşkın ve heyelan anlarında mobil haberleşme sürekliliği hayati önem taşır. **TowerGuard 3D**; 3B LiDAR/fotogrametrik yüzey modellerini (DSM), **Sentinel-1 InSAR** milimetrik zemin deformasyon hızlarını ve saha enerji parametrelerini birleştiren **fizik-bilgili Açıklanabilir Yapay Zekâ (XAI)** tabanlı bir **5G/6G Altyapı Dijital İkizidir**:

1. **3B 1. Fresnel Bölgesi & mmWave Görüş Hattı (LoS) Analizi:** 3.5 GHz ve 28 GHz backhaul linklerinde bina/ağaç engellerini ve yağış zayıflamasını (dB) hesaplayarak pasif röle/anten yükseltme ihtiyacını tespit eder.
2. **Çoklu Afet Geomatik Risk Füzyonu:** Sentinel-1 InSAR zemin oturma/kayma hızı ($\text{mm/yıl}$), yamaç eğimi, Vs30 sismik zemin büyütmesi ve taşkın riskini birleştirerek yıkım/kesinti riski yüksek kulelere **Karasal Olmayan Ağ (NTN / Uydu) yedekleme + temel takviyesi** önerir.
3. **72 Saat Kesintisiz Enerji Otonomisi:** Şebeke elektriği kesildiğinde kule yükünü (kW) 72 saat besleyecek **Mini-GES + LiFePO4 batarya** kapasite açığını ve bütçe kısıtlı güçlendirme portföyünü optimize eder.

> **Örnek / Sentetik Veri Bildirimi:** `data/synthetic_5g_towers.geojson` tamamen **örnek/sentetik** olup gerçek operatör kule koordinatı veya ticari sır içermez. Harici API anahtarı gerektirmeden %100 çevrimdışı çalışır.

## Hızlı Çalıştırma (Offline)

```bash
python -m src.cli --budget 18000000
python -m src.server --port 8001
python -m unittest discover -s tests -v
```

Detaylı dokümanlar: [`docs/proposal_tr.md`](docs/proposal_tr.md) • [`docs/architecture.md`](docs/architecture.md) • [`docs/team_roles.md`](docs/team_roles.md) • [`docs/pitch_and_demo.md`](docs/pitch_and_demo.md)
