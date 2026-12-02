# Post-prodüksiyon ve bağımsız kalite

**Seslendirme ve altyazı.** Ses metnini doğal konuşma süresine göre prova et. Başka birine ait ses kullanılacaksa kullanım hakkını kayda geçir. Türkçe isimleri, sayıları ve yabancı kısaltmaları dinleyerek düzelt. Zamanlı JSON'daki saniyeleri proje fps ile çarp, yuvarla, çakışan altyazı sürelerini gider. Her altyazı anlamlı bir sözcük grubunu kapsasın.

```bash
python scripts/post.py tts anlatim.txt voice.wav --model modeller/tr.onnx
python scripts/post.py transcribe voice.wav kelimeler.json --model modeller/whisper-ct2 --language tr
python scripts/post.py visemes voice.wav agiz.json --language tr
```

Piper için ONNX ve .onnx.json eş olmalıdır. Kullanılan model kartındaki eğitim verisi ve ses lisansını proje amacına göre değerlendir. Testte kullanılan tr_TR-dfki modelinin veri kartı CC BY-NC-SA 4.0 belirtir; ücretli kampanya için hak incelemesini ayrıca yap. Modeli ve test WAV'ını dağıtıma eklemedik. [Model kartı](https://huggingface.co/rhasspy/piper-voices/blob/main/tr/tr_TR/dfki/medium/MODEL_CARD)

Faster Whisper yerel CT2 model dizinini kullanır. Rhubarb, İngilizcede pocketSphinx, Türkçede phonetic recognizer ile zamanlı ağız ipuçları üretir. Karakterin shape key veya 2B rig pozlarını bu ipuçlarına bağla; bu bağlamayı yapmadan konuşan karakter videosu teslim edilmiş sayılmaz. /m/, /b/, /p/ kapanışlarını sesle kare adımlayarak kontrol et.

**Miks.** Seslendirme, müzik ve efektleri ayrı WAV tut. Master ses katmanlarını proje karesine göre geciktirir, 48 kHz'e dönüştürür ve AAC'ye kodlar. qc.json içindeki input_i ve input_tp, bitmiş AAC sesin ölçümüdür. Platformun hedef loudness değeri varsa stem'de iki geçişli loudnorm uygula, yeniden miksle ve teslim dosyasında tekrar ölç. Gerçek dinleme değerlendirmesini ayrı kaydet.

**Renk.** Kaynak çekimin pozlama ve beyaz dengesini düzelt, giriş renk uzayını belirle. HLG/PQ/log girişleri için doğru görüntü dönüşümünü yap, LUT sırasını bir test karesi ile kontrol et. Ortak kurgu yolu SDR Rec.709 dağıtım kopyasıdır. Master bitstream renk işaretleri kamera dönüşümünün kanıtı değildir.

**Formatlar.** Aşağıdaki komutlar bitmiş MP4’ten WebM veya kurgucu için ProRes oluşturur. Bu transkodun 10-bit kapsayıcısı kaynakta bulunmayan renk ayrıntısını geri getirmez. Arşiv master gerekiyorsa özgün karelerden finish yap. OTIO resim kesimlerini ve cache’teki gerçek plate yollarını saklar; taşırken medya dosyalarını da gönder ve relink et.

```bash
python scripts/post.py webm final.mp4 web.webm
python scripts/post.py prores final.mp4 kurgu.mov
python scripts/post.py otio PROJE resim-kurgusu.otio
python scripts/master.py verify PROJE
```

**Yayın kabulü.** Boyut, kare sayısı, FPS, süre, codec, pixel format, Rec.709 işaretleri, ses varlığı, ses süresi, sample rate, sonlu loudness, istenen true peak sınırı ve tam decode denetlenir. Estetik kontrolde örnek kareler, sahne geçişleri, titreşim, yazı taşması, coğrafi/veri doğruluğu, ses senkronu ve telaffuz için ayrı kanıt iste. Yalnız gerçekten kontrol edilen yönlere onay ver.
