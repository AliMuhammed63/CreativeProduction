---
name: creative-production-master
description: Hedefi yaratıcı brief, storyboard, ses ve sahne kaynakları üzerinden gerçek yayına hazır video teslimine dönüştür. Use for end-to-end video production, cinematic editing, CGI, VFX, UI motion, animation, advertising, documentaries and educational media with Blender, HyperFrames, Remotion, Motion Canvas and FFmpeg.
---

# Creative Production Master

Kullanıcıdan gelen hedefi prodüksiyon brifi kabul et. İstenen ürün için gerçekten dosya oluştur, araç çalıştır, render al, doğrula ve teslim et. Tüm yollar bu dosyanın bulunduğu klasöre göredir.

**Windows:** `python` yerine skill klasöründeki `.venv\Scripts\python.exe` kullan (Python 3.12, Pillow ve mcp kurulu). `--browser` verilmezse Chrome, yoksa Edge otomatik bulunur; Blender PATH'te değilse `C:\Program Files\Blender Foundation\Blender*` taranır. `CREATIVE_BROWSER` ve `CREATIVE_BLENDER` ortam değişkenleri bunları geçersiz kılar. winget ile kurulan FFmpeg, yeni terminal açmadan bulunur.

1. **Brief ve erişim.** `python scripts/master.py doctor` ile araçları kontrol et. `python scripts/master.py start PROJE "HEDEF"` ile yeni iş alanını aç. Mevcut projede dosyaları oku. Amacı, izleyiciyi, kullanım yerini, gerçek girdileri, süreyi, oranı ve kabul ölçütlerini brief.json içine işle. Eksik estetik tercihler için geri alınabilir karar ver. Ürün, sayı ve gerçek kişi bilgisi gerektiren yerde kaynak kullan.
2. **Yönetim.** [Üretim planını](references/production.md) ve [araç seçimini](references/research.md) aç. Özgün senaryoyu, storyboard’u ve ses çizelgesini yaz. Kullanıcının fikri için demo assets kullanmak yerine hedefe özgü native sahne, medya veya model üret. Demo yalnız kendisi örnek olarak istendiğinde kullanılır.
3. **Görevlendirme.** Host izin veriyorsa yön, storyboard, görüntü, ses ve inceleme rollerini ayrı uzmanlara dağıt. Her uzman tek çıktı alanına yazsın. Görüntü ve ses storyboard’dan sonra paralel ilerleyebilir. İş devrini `python scripts/workflow.py PROJE complete ROL` ile kayıt altına al. Alt ajan yoksa sırayla çalışıp inceleme düzeyini açıkla.
4. **Kaynak üretimi.** [Sözleşmeye](references/manifest.md) göre project.json yaz. Ürünün gerçek malzemesi ve kamera için .blend, UI için React veya HTML, açıklayıcı animasyon için Motion Canvas, kullanıcı çekimleri için FFmpeg kullan. İlgili motorları seç, bağımlılıkları [kurulum profili](references/start.md) ile sağla. Üretim tarzını, renk kararını ve asset haklarını proje dosyasında tut.
5. **Render ve kurtarma.** `python scripts/master.py plan PROJE` ile sahne sürelerini kontrol et. `python scripts/master.py run PROJE --browser CHROME_YOLU` çalıştır. Tarayıcı kullanmayan işte bayrağı çıkar. Başarısız sahnede cache/ID/HASH/engine.log ve hata mesajını incele. Kaynağı düzeltip run komutunu tekrarla. Başarılı proje sürümü out/current.json ile belirlenir.
6. **Bağımsız denetim.** Ayrı incelemeci `python scripts/master.py verify PROJE` ile teslimi yeniden açsın. Render edilen orta kareleri, ilk/son kareleri, tam hızda oynatımı, sesi, altyazı zamanlamasını ve briefi karşılaştırsın. Bulguya kare ve çıktı hash’i eklesin. Reklam ve belgesel gibi içeriklerde gerçek iddia ve lisans kontrolünü teknik testten ayrıca yap.
7. **Teslim ve öğrenme.** MP4, gerekli format varyantları, SRT/VTT, kaynak dosyaları ve ölçümleri gönder. [Post-prodüksiyon rehberi](references/finishing.md) ile ses, dudak ipuçları, ProRes/WebM ve OTIO üret. `python scripts/workflow.py PROJE note "DERS VE KANIT"` ile yerel hafızayı güncelle. Sürüm kapsamı ve test koşulları [test raporunda](references/test-report.md).

Ağa veya masaüstüne erişmeyen istemcide işi yetkili yerel CLI/MCP yürütücüsüne aktar. Bitmiş medya dosyası bulunmayan bir aşamayı tamamlanmış gösterme. Kendi başına harcama/yayın işlemi başlatma.
