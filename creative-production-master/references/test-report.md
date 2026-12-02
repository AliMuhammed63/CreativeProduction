# Dağıtım kabul raporu · 1 Aralık 2026

Test ortamı Linux x86-64, Python 3.12, Node 24, Blender 4.3.2, FFmpeg 7.1 ve yerel headless Chromium. Yürütücü yeniden açıldıktan sonra bu dağıtımın kodu ile aşağıdaki denemeler tekrar yapıldı. Makinece okunabilir ölçümler release-tests/ altındadır.

| Deneme | Gerçek sonuç | Sınır |
|---|---|---|
| Eksen: beş motor tek zaman çizelgesi | HyperFrames ile giriş, Motion Canvas çizimi, Blender Cycles 3B heykel, FFmpeg ile kesit ve Remotion Web Renderer ile kapanış. 768×432, 24 fps, 204 kare, 8,5 sn MP4. Ses, SRT ve VTT teslim edildi. | Temsilî kısa render. Tam film için süre ve görsel kalite sahne bazında ölçülür. |
| Kırma / Eşik: bağımsız dikey üretim | Ayrı üretici Python ve FFmpeg ile 4 plan, 720×1280, 288 kare, 12 sn, AAC stereo. Tam decode geçti. Miks −17,94 LUFS ve −3,61 dBTP. Kaynak ZIP açılıp aynı MP4 tekrar oluşturuldu. | Fiziksel hoparlörle dinleme yapılmadı. Bu ikinci örnek bağımsız üretim hattına aittir. |
| 4K ve 8K | 3840×2160 ve 7680×4320 için 12'şer kare FFmpeg planı gerçek boyutunda kodlandı. Tüm kareler çözüldü. | Kaynak grafik ölçeklendi. Uzun metraj, fotogerçekçi native 8K veya 8K Blender hız ölçümü değildir. |
| Ses | Piper ve tr_TR-dfki ile 22.050 Hz Türkçe WAV, Rhubarb ile zamanlı ağız pozu, Faster Whisper tiny ile kelime zamanlı JSON üretildi. | ASR bazı kelimeleri ve özel adı yanlış tanıdı. Metni düzeltmek ve karaktere rig uygulamak gerekir. Üçüncü taraf ses modeli dağıtılmıyor. |
| Kurgu teslimi | VP9 WebM ve ProRes 422 HQ MOV kodlandı; decode, kare sayısı ve ses varlığı kontrol edildi. OTIO zaman çizelgesi yazıldı ve yeniden okundu. | ProRes testi SDR dağıtım dosyasından transkod. OTIO resim kesimlerini aktardı. |
| Yerel MCP | Gerçek stdio istemcisi initialize, plan_project, render_project ve verify_delivery adımlarını başarıyla yürüttü. | Özel web/Blender kaynakları için yerel ajan CLI yolu kullanılır. |
| Yeniden çalıştırma | Smoke testi iki sürüm üretti, ikinci çalıştırmada sahne cache isabetini, altyazıyı ve mükerrer ID reddini doğruladı. | Cache sistem fontları değiştiğinde toolchain alanıyla yenilenmelidir. |
| Araştırma | 34 depo karşılaştırıldı; upstream-snapshot.json içindeki 29 kaydın commit kimliği ayrıca alındı. | Beş sorgunun commit bilgisi API üzerinden alınamadı. Katalogdaki alternatiflerin tümü çalıştırılmadı. |

## Windows 11 ek kabul testi · 2 Aralık 2026

Windows 11 Pro (x64), Python 3.12, Node 24.20, winget ile Gyan.FFmpeg ve Blender 5.3, Google Chrome. Windows düzeltmeleri bu sürümde (bkz. CHANGELOG).

| Deneme | Gerçek sonuç | Sınır |
|---|---|---|
| release-tests/smoke.py | Geçti: render, SRT, tam decode, değişmez sürüm, cache isabeti, mükerrer ID reddi. | — |
| scripts/demo.py (Eksen, beş motor) | HyperFrames, Motion Canvas, Blender 5.3 Cycles, FFmpeg ve Remotion Web Renderer ile 204 kare render edildi; master.py verify 12/12 kontrolü geçti. | Blender 5.3 ile; özgün test 4.3 idi. |
| Özgün 1080×1920 dikey proje (dört native sahne) | HyperFrames, Motion Canvas ve Remotion native kaynaklarıyla 450 kare; verify 12/12, −12,4 LUFS, −2,7 dBTP. | Ses profili (Piper/Whisper/Rhubarb) Windows'ta test edilmedi. |

**Platform kapsamı.** Esas kabul testi Linux'ta, ek uçtan uca test Windows 11'de yapıldı. macOS ve Claude'un bulut çalışma ortamında birebir uçtan uca test yapılmadı. Araç profilleri ve çalıştırıcı erişimi kurulum kılavuzunda yazılıdır. Eski Remotion sunucu renderer'ı ilk denemede ağ arayüzü erişim kısıtına takıldı. Teslim edilen beş motorlu film Remotion’ın resmî tarayıcı renderer'ını kullandı. AE, harici ComfyUI, Natron, HDR/ACES ve topluluk Blender MCP eklentisi için bu dağıtımda native kabul testi yoktur.

**Tekrar.** scripts/demo.py ile yeni Eksen projesi oluştur. Çıkan out/current.json yolundan MP4 ve ölçümleri aç. Tam doğrulama için scripts/master.py verify PROJE, kısa kurulum testi için python release-tests/smoke.py çalıştır. Yaratıcı kabulde amaç, estetik ve bilgilerin doğruluğu ayrıca incelenmelidir.
