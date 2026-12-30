# TowerGuard 3D — Proje Başvuru Teklifi, Mimari ve Sunum Özeti

* **Proje Adı:** TowerGuard 3D — 5G/6G Haberleşme Altyapıları İçin 3B Görüş Hattı ve Çoklu Afet Dayanıklılık Dijital İkizi
* **1. Tercih Tema:** Yeni Nesil Haberleşme ve Ağ Teknolojileri
* **2. Tercih Tema:** Havacılık, Uzay ve Çift Kullanımlı Teknolojiler
* **3. Tercih Tema:** Bulut Bilişim, Veri Merkezleri ve Dijital Altyapılar
* **Resmî Başvuru Ekibi (3 Kişi):** Aziz Er *(Proje Sorumlusu)*, Ayça İdil Özbek, Sude Şuara Karakuş

## Problem ve Çözüm
Afet anlarında baz istasyonları üç temel nedenle devre dışı kalır: (1) heyelan, sıvılaşma veya taşkın kaynaklı kule/temel hasarı, (2) 5G mikrodalga/mmWave (28 GHz) radyolink hatlarında 3B bina/ağaç büyümesi ve sağanak yağış nedeniyle oluşan 1. Fresnel bölgesi görüş hattı (LoS) kaybı ve (3) şebeke elektriği kesildiğinde 72 saatlik kritik eşiğin altına düşen batarya otonomisi.

**TowerGuard 3D**, İHA/LiDAR 3B yüzey modeli (DSM), Sentinel-1 radar interferometrisi (InSAR $\text{mm/yıl}$ zemin deformasyonu), taşkın/Vs30 katmanları ve kule güç modelini tek bir **Açıklanabilir Yapay Zekâ (XAI)** karar motorunda birleştirir. Sabit altyapı bütçesi altında hangi kuleye **Temel Takviyesi + NTN Uydu Yedekleme**, hangisine **3B Fresnel Röle Optimizasyonu**, hangisine **Mini-GES + LiFePO4 Batarya** kurulacağını optimize eder.

## Uluslararası Standart ve Bilimsel Literatür Dayanağı
1. **ITU-R P.838-3 & ITU-R P.530-18:** 28 GHz mmWave linklerde yağış özgül zayıflaması ($\gamma_R = k_H R^{\alpha_H}$; $k_H = 0,2051$, $\alpha_H = 0,9679$) ve 1. Fresnel bölgesi %60 açıklık kriteri doğrudan fizik motoruna kodlanmıştır.
2. **Aslan, G., Çakır, Z. vd. (2018/2019, *Remote Sensing*):** İTÜ araştırmacılarının İstanbul'da Sentinel-1 PS-InSAR ile tespit ettiği alüvyon/dolgu sahil alanlarındaki **10–15+ mm/yıl** düşey zemin çökme hızları risk eşiklerinin kalibrasyonunda esas alınmıştır.
3. **AFAD & TBDY-2018:** $V_{s30}$ kayma dalgası hızına dayalı zemin büyütme sınıfları (`ZE < 180 m/s`, `ZD 180–360 m/s`) sismik kırılganlık indeksine entegre edilmiştir.
