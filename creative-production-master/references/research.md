# Üretim araçlarının GitHub karşılaştırması

34 proje; ölçütler kaynak düzenlenebilirliği, teknik işlev, gerçek otomasyon arayüzü, veri aktarımı, bağımlılıklar ve dağıtım koşullarıdır. Her plan için işi en iyi yapan motoru seç. Katalog alternatiflerini makineye topluca kurma.

React ile yazılmış üründe Remotion bileşenleri yeniden kullanır. HTML/CSS mevcutsa HyperFrames tasarımın DOM yapısını korur. Motion Canvas bir çizginin eğriye dönüşmesi gibi adımları zamanlamakta avantajlıdır. Blender gerçek perspektif ve aydınlatma sağlar. FFmpeg bu dört motorun ürettiği planları kare düzeyinde birleştirir. Kaynak dosyaları ortak JSON manifesti ve render edilmiş planlarla bağlanır. Motorlar arasında otomatik kayıpsız kaynak-kod dönüşümü varsayılmaz.

Remotion için kuruluşun uygunluk durumuna göre ücretsiz veya şirket lisansı uygulanabilir. FFmpeg derlemesinin konfigürasyonu, model ağırlığı, font ve stok medya lisanslarını ayrıca incele. Kataloğa alınmak üçüncü taraf paketinin bu ZIP ile dağıtıldığı anlamına gelmez. [Remotion lisansı](https://www.remotion.dev/license) · [FFmpeg lisansı](https://ffmpeg.org/legal.html)

| Depo | İş | Seçim gerekçesi | Kapsam |
|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML ve GSAP arayüz animasyonu | Var olan HTML’i kareye göre ilerleyen zaman çizelgesine bağla. Yerel JS, font ve medya birlikte taşınır. | Yerleşik render |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | React ile sürümlenebilir UI ve veri sunumu | Seri varyantlarda bileşenleri props ve kareyle yönet. Web Renderer ile WebCodecs, sunucu yolunda ayrı Chromium gerekir. | Yerleşik render |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 2B diyagram, kod ve açıklayıcı animasyon | Birbiriyle zamanlanan çizimlerde generator kullan. Vite, FFmpeg exporter ve Chromium ile MP4 üret. | Yerleşik render |
| [blender/blender](https://github.com/blender/blender) | Fiziksel kamera, malzeme, ışık ve CGI | Kamera paralaksı, gölge ve yansıma için .blend sakla. Cycles PNG sekansını montaja ver. | Yerleşik render |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | Kesme, renk, zamanlama ve teslim | Bağımsız planları normalize et. Ses katmanlarını miksle, LUT uygula, son ürünü ffprobe ve tam decode ile ölç. | Yerleşik render |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Remotion uzmanlık kuralları | Seçilen Remotion sürümüyle ilgili başvuru modülünü kullan. Lisans koşullarını kullanıma göre doğrula. | Resmî uzmanlık kaynağı |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Platformlar arası skill sözleşmesi | SKILL.md ve göreli kaynak dizinlerini tek paket içinde taşı. | Biçim referansı |
| [anthropics/skills](https://github.com/anthropics/skills) | Claude için örnek skill yapıları | Modüllerin aşamalı yüklenişini karşılaştır. Alt paketlerin dağıtım haklarını ayrı değerlendir. | Örnek koleksiyon |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | Host ile yerel yürütücü arasında MCP | Python stdio MCP ile izinli proje kökü altında plan, render ve doğrulama sun. | Yerleşik adaptör |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Etkileşimli Blender oturumu | Kompozisyon üzerinde canlı DCC düzenlemesi gerektiğinde. Üçüncü taraf eklenti; arka plan renderı için zorunlu değil. | Alternatif MCP |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Protokol örnekleri | Bir servis gerçekten gerekli olduğunda yetenek ve veri erişimini incele. | Referans MCP |
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | NLE resim kurgusu | Kesim listesi, frame rate ve dış medya referanslarını taşı. Ses miksini ayrıca ver. | İsteğe bağlı adaptör |
| [mltframework/mlt](https://github.com/mltframework/mlt) | Çok kanallı masaüstü kurgu | MLT XML ile Kdenlive uyumlu bir zaman çizelgesi gerektiğinde. | Alternatif |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | Etkileşimli video kurgu | Proxy, çoklu iz ve manuel montaj isteyen editöre devir için. | Alternatif |
| [OpenShot/libopenshot](https://github.com/OpenShot/libopenshot) | Kurgu kitaplığı | C++ tabanlı yerel uygulamaya gömülen timeline için. | Alternatif |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | Çekim ayırma | Uzun arşiv çekiminde kesim adayları çıkar; hızlı ışık değişimlerinde yanlış kesimleri kontrol et. | Alternatif |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | Renk yönetimi | Kamera log veya ACES için giriş uzayı, config ve ekran dönüşümünü birlikte kaydet. | İleri renk hattı |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | Lineer, çok kanallı görüntü | Beauty, depth, matte ve alpha katmanlarını VFX aşamasında koru. | İleri VFX hattı |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | EXR ve görüntü dizisi denetimi | Çözünürlük, boş kare, kanal, NaN ve metadata kontrolleri. | İleri VFX hattı |
| [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron) | Düğüm tabanlı kompozit | Keying, roto ve plate birleştirme için proje ve son plate'i birlikte teslim et. | Alternatif |
| [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | Geniş sahne ve asset değişimi | Çoklu DCC ortamında referansları ve katmanları sakla; materyal uyumunu örnek karede denetle. | Alternatif |
| [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) | Blender glTF aktarıcısı | Web ürünü veya PBR varlığını Blender sahnesine taşı. Ölçek, UV ve doku yollarını kontrol et. | Blender eklentisi |
| [opencv/opencv](https://github.com/opencv/opencv) | Görüntü takibi ve kalibrasyon | Plate üzerindeki işaretleyiciyi takip et; kayma ve lens bozulmasını örnek karelerde ölç. | Alternatif |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Üretken görsel iş akışı | Model, seed, workflow ve ağırlık lisansını kayda geçir. Görseli bağımsız plate olarak bağla. | Alternatif |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Matematik ve öğretici animasyon | Eşitlik adımları, şekil ispatı ve fonksiyonları programatik canlandır. LaTeX gereksinimini ölç. | Alternatif |
| [vega/vega-lite](https://github.com/vega/vega-lite) | Veri grafikleri | Eksen, birim, payda ve kaynaklı tabloyu spec ile sakla; animasyonu ayrı kompozite bağla. | Alternatif |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | Yerel TTS | Çevrimdışı ONNX ses modeli ve config gerekir. Türkçe isim ve rakam okunuşunu dinle. | İsteğe bağlı adaptör |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Konuşma çözümü | Ses dosyasından kelime zamanları al. CPU üzerinde int8; model dizini ayrıca gerekir. | İsteğe bağlı adaptör |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | Kelime ve konuşmacı hizalama | Çok konuşmacılı işte dil modeli ve gerekirse diarization izni gerekir. | Alternatif |
| [DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Ağız pozu zamanlama | Sesten ağız ipuçları üret. Türkçe phonetic modunu rig üzerinde kontrol et. | İsteğe bağlı adaptör |
| [audacity/audacity](https://github.com/audacity/audacity) | Ses düzenleme | Diyaloğu spektral görünüm ve dinleme üzerinden temizle. WAV stem bırak. | Alternatif |
| [LMMS/lmms](https://github.com/LMMS/lmms) | Özgün müzik ve sekans | Enstrümanları ve düzenlemeyi ayrı projede tut. MIDI, miks ve stem teslim et. | Alternatif |
| [librosa/librosa](https://github.com/librosa/librosa) | Müzik analizi | Tempo ve onset'leri kurgu vuruşu adayı olarak kullan; final kesimini dinleyerek belirle. | Alternatif |
| [xiph/rnnoise](https://github.com/xiph/rnnoise) | Konuşma gürültüsü azaltma | Diyalogda A/B karşılaştırması yap, müzik ve foley'i ayrı tut. | Alternatif |

## Sürüm yönetimi ve yeni araç alımı

runtime/package-lock.json ve browser/package-lock.json, sürüm ve npm bütünlük hash’lerini sabitler. Remotion 4.0.543, HyperFrames 0.9.45, Motion Canvas 3.17.2 ve Vite 5.4.21 temel profildir. Güncel depo HEAD’i kurulan sürüm değildir. scripts/discover.py --repo owner/repo --out sonuc.json tek depo için güncel commit ve lisans ipucu toplar. --find ile yeni aday ara. Sonucu projeye eklemeden önce lisans ve bakım durumunu incele, küçük bir gerçek sahne çalıştır, çıktının fps/alpha/renk/format uyumunu ölç. Bir bozulma varsa önceki kilide dön.

[Remotion resmî Skills](https://www.remotion.dev/docs/agents/skills) · [HyperFrames CLI ve Skills](https://github.com/heygen-com/hyperframes/tree/main/skills) · [Motion Canvas render](https://motioncanvas.io/docs/rendering/) · [Remotion Web Renderer](https://www.remotion.dev/docs/web-renderer/render-media-on-web) · [FFmpeg filtreleri](https://ffmpeg.org/ffmpeg-filters.html) · [Agent Skills standardı](https://agentskills.io/specification)
