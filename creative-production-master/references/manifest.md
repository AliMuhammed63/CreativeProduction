# Manifest ve düzenlenebilir sahneler

Tam çalışan örneği scripts/demo.py PROJE --prepare-only ile oluştur. Manifestin zaman birimi tam karedir.

| Alan | Değer |
|---|---|
| title; width; height; fps | Proje adı, çift piksel ölçüleri, 12–60 tam sayı FPS. Uzun kenar en çok 7680, kısa kenar 4320. |
| theme | bg, fg, accent için altı haneli hex. |
| shots | Sıralı planlar. Her planda benzersiz küçük harfli id, engine, title ve frames. 2–600 saniyelik üst sınıra karşılık gelen kare aralığı: minimum 2 kare, maksimum fps × 600. |
| source | assets/ altındaki çekim, resim veya .blend. FFmpeg için zorunlu. Görüntü dosyası plan boyunca tutulur. |
| native | Projede native/ altında isteğe özel kaynak dizini. Motorun oluşturulan temel dosyalarının üzerine uygulanır. |
| inFrame; first; samples; denoise | FFmpeg çekiminde proje FPS'inde giriş; Blender'da ilk kare, Cycles örnek sayısı ve isteğe bağlı denoise. |
| fadeIn; fadeOut; lut | Siyah açılma/kapanmanın kare sayısı; isteğe bağlı assets/look.cube. Karmaşık geçişi iki planı içeren native sahnede üret. |
| audio | path, start (kare), gain (0–4). Çekim sesi gerekiyorsa WAV'a çıkarıp ayrı ekle. Teslimde 48 kHz mikslenir. |
| captions | start dahil, end hariç, text. Artan, çakışmayan aralıklar. SRT ve WebVTT yanda teslim edilir. |
| maxTruePeak; toolchain | İsteğe bağlı dBTP üst sınırı; sistem fontu, yürütücü sürümü veya renk ayarları değişince cache'i yenilemek için toolchain değeri. |

```json
{"title":"Atölye","width":1080,"height":1920,"fps":24,"theme":{"bg":"#182B30","fg":"#FFF1DC","accent":"#DD975E"},"shots":[{"id":"urun","title":"Kâğıt lamba","engine":"blender","source":"assets/lamba.blend","frames":72,"samples":48},{"id":"yakindan","title":"Kat izleri","engine":"ffmpeg","source":"assets/detay.mp4","inFrame":24,"frames":48,"fadeOut":6}],"audio":[{"path":"assets/miks.wav","start":0,"gain":1}],"captions":[{"start":0,"end":67,"text":"Kâğıt, ışığın biçimini değiştirir."}]}
```

**Native kaynaklar** — Remotion Web için Scene.tsx adlı dosyadan Scene isimli React bileşeni export et; spec.json içinden shot ve global değerleri al. Motion Canvas için src/scene.tsx ile makeScene2D yaz. HTML için index.html, yerel medya ve seek edilebilir paused GSAP timeline kullan. Blender modelini ve kamerayı .blend içinde tanımla. source verilmeyen Blender sahnesi yalnız örnek kinetik heykeli oluşturur. FFmpeg girişleri letterbox ile sığdırılır; özgün dikey kadraj gerekiyorsa yeni oran için kaynak düzenini değiştir.

**Çıktı düzeni** — cache/ID/HASH/source düzenlenebilir kaynak, plate.mp4 normalize edilmiş plan ve render.json hash kaydıdır. out/current.json en son başarılı revizyonu gösterir. out/runs/REV içinde final.mp4, project.json, timeline.json, sources.json, qc.json, altyazılar ve orta kareler yer alır. Orijinalleri ayrı sakla. Sahne, kaynak veya yürütücü değişikliği farklı cache anahtarı oluşturur. Proje kilitliyse kayıtlı PID'yi kontrol etmeden kilidi kaldırma.

**Gelişmiş motion modülü** — scripts/studio.py, title/card/map/native, GeoJSON rota geometrisi, Remotion sunucu renderer'ı, HTML ve AE JSX devri için alternatif düzenleme modülüdür. Ayrı schemaVersion=1/scenes manifesti kullanır; modules/ ve schemas/project.schema.json bu modül içindir. master.py'nin shots manifestini buna doğrudan verme. Harita/AE gerekirse bağımsız bir alt proje üretip bitmiş planı master'ın FFmpeg sahnesine bağla.
