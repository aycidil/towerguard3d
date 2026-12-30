# TowerGuard 3D — Sistem Mimarisi, Ekip Görevleri ve 3 Dakikalık Sunum Rehberi

## 1. Mimari Akış
1. **Veri Katmanı:** 3B DSM/LiDAR nokta bulutu, Sentinel-1 InSAR deformasyon hızı, Vs30 zemin ve taşkın indeksi, kule yük/batarya/mini-GES alanı *(MVP'de %100 sentetik `data/synthetic_5g_towers.geojson` kullanılır; gizli operatör verisi ve kişisel veri içermez, KVKK tam uyumludur)*.
2. **Fizik Motoru (`src/resilience.py`):** 1. Fresnel yarıçapı $r_1 = 17,32\sqrt{(d_1 d_2)/(f_{\text{GHz}} D)}$, yağış/engel zayıflaması (dB), çoklu afet risk indeksi ve 72 saat enerji otonomisi denklemleri.
3. **XAI & Portföy Optimizasyonu:** 4 müdahale sınıfı (`CRITICAL_RETROFIT_NTN`, `LOS_RELAY_OPTIMIZATION`, `SOLAR_BATTERY_UPGRADE`, `RESILIENT_NOMINAL`) ve bütçe kısıtlı abone koruma maksimizasyonu.

## 2. Ekip Görev Dağılımı
* **Aziz Er (Proje Sorumlusu):** 3B nokta bulutu/DSM üretimi ve 1. Fresnel görüş hattı engel algoritması.
* **Ayça İdil Özbek:** Sentinel-1 InSAR afet analizi ve kule başı Mini-GES + batarya 72 saat enerji otonomisi modeli.
* **Sude Şuara Karakuş:** 2.5B interaktif topoloji haritası, XAI risk kartları ve 3 dakikalık jüri sunumu.

## 3. 3 Dakikalık Demo Senaryosu
1. Normal senaryoda 12 sentetik kulenin Fresnel link haritası gösterilir (`SYN-TWR-08` sahil dolgu zeminde 19,4 mm/yıl InSAR oturmasıyla kırmızı alarm verir).
2. `SYN-TWR-03` (28 GHz mmWave) seçilerek %46 bina engeli nedeniyle Fresnel koridoru daralması ve pasif röle önerisi gösterilir.
3. Üst menüden **"Deprem + Şiddetli Sağanak"** stres testi seçilip bütçe kaydırıcısıyla korunan nüfusun anlık optimizasyonu sunulur.
