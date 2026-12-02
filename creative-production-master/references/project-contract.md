# Ortak proje sözleşmesi v1

`project.json`: schemaVersion=1, title, brief, width/height (çift), fps (12–60 integer),
theme {background,foreground,accent,muted: #RRGGBB; font: aile adı}, scenes, audio, captions.
Dosyayı önce `validate` ile kontrol et. Gerçek uygulanan doğrulama studio.py içindedir;
JSON Schema editör yardımıdır.

Her sahne: id (benzersiz küçük harf/tire), kind (title/card/map/footage/native),
engine (auto/remotion/hyperframes/aftereffects), durationFrames, title, isteğe bağlı subtitle.
Sahneler sıralıdır, süreleri toplamı master süresidir. Cross-engine geçiş kesmedir;
sinematik geçiş sahnenin kendi native motoru içinde yazılır. Otomatik xfade yoktur.

- title: başlık/alt başlık/çizgi.
- card: counter, en çok 3 [label,value] alanı; media varsa PNG/JPEG.
- footage: media zorunlu; PNG/JPEG veya MP4/MOV/WebM. Ses ortak audio dizisindedir.
- map: route [[lng,lat]...], pins [{coordinate:[lng,lat],label}], isteğe bağlı geojson,
  zoom 1–5. geometry Python adaptörü tarafından hesaplanır.
- native: nativeDir 'native/my-shot'; Remotion için entry.tsx, HyperFrames için
  index.html. Yerel varlıklar aynı klasörde; paket script'i çalıştırılmaz.

Starter native code cache hash'ine girer. Native metadata çıktısı JSON'daki kare/süre
ve boyutla eşleşmezse QC başarısız olur. Native projelerin gömülü sesi final montajda
kullanılmaz; final audio dizisi tek ses kaynağıdır.

Dosya yolları proje/assets altında kalır, URL/traversal/symlink kabul edilmez.
Altyazı zamanları global master kareleridir. Projede sources/rights notları DESIGN.md'de
veya rights.json'da tutulabilir; motor bunların hukuki doğruluğunu otomatik kanıtlamaz.

Her özellik her motorda eşdeğer değildir; compatibility.md belirleyicidir.
