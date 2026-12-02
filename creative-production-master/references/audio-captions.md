# Ses ve altyazı

`audio`: [{path:'assets/narration.wav',gain:1,startFrame:0}, ...]. Yerel WAV/MP3/M4A/
AAC/FLAC desteklenir; 48 kHz'e çevrilir, başlangıç gecikmesi uygulanır, mix ve limiter
sonrası AAC 256 kbps çıkar. Otomatik konuşma ducking'i, LUFS master veya TTS yoktur.
Mevcut video sesi varsayılan olarak final mix'e taşınmaz; ayrı dosya olarak ekle.

`captions`: [{startFrame:15,endFrame:90,text:'Örnek metin'}]. Sıralı ve çakışmasız olmalı.
FFmpeg/libass ile görüntüye işlenir; SRT ve WebVTT yan dosyaları da çıkar.
Cümleyi önceden satırla (en çok iki satır tavsiye); uzun metnin okunurluğu insan kontrolüdür.
Altyazı motor fontundan bağımsız DejaVu Sans ister; Türkçe glifleri ve platform fontlarını kontrol et.

Canlı çeviri, ASR ve otomatik kelime zamanlaması dış sağlayıcı adaptörüdür; paket bunları
uygulanmış saymaz. Host yetkili bir sağlayıcıyla metin oluşturduğunda zamanlamayı bu
sözleşmeye dönüştür. Özel kullanıcı sesini dışarı göndermeden önce mevcut yetkiyi doğrula.
Gerçek zamanlı çeviri sıfır gecikme değildir; final dilde sözcük sırası yeniden zamanlanmalıdır.
