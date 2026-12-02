# Ultra Motion Maps

Kaynak: iart-ai Map Animation Skills, MIT. Harita modülü motor değildir;
Remotion veya HyperFrames sahnesine ortak projeksiyon verisi üretir.

- `[longitude, latitude]` sırasını koru. Web Mercator: ±85° sınırı.
- Polygon/MultiPolygon ve bunları içeren GeoJSON FeatureCollection desteklenir.
  İç halkalar even-odd dolguyla korunur. Boş/bozuk geometriyi reddet.
- Rota, pin ve bölgeleri aynı projeksiyonla dönüştür. Hayalî çizimi gerçek coğrafya gibi sunma.
- Antimeridyen aşan veri ve kutup projeksiyonu starter'da desteklenmez; açık hata döner.
- Etiketler okunabilir ve yatay kalsın. Zoom arttıkça metin boyutunu kontrol et.
- Kaynak skill'in 12 fps stutter'ı isteğe bağlı estetik tercihtir. Varsayılan 30 fps'dir.
  graphicsFps sadece Remotion'da desteklidir; 30→12 için zamanı gerçek oranla kuantize et.
- Earth Studio kamera/uydu görüntüsü için dış hesap, erişim, kullanım/atıf koşulları ve
  AE gerekir. Bu pakette otomatik Earth Studio API istemcisi veya lisanslı harita verisi yoktur.
- GeoJSON kaynağı/lisansı proje rights kaydında tutulmalı. Rota noktaları yol ağına
  otomatık oturtulmaz; verilen polyline boyunca ilerler.

Kaynak rehber ([Teknik kaynak](https://github.com/iart-ai/map-animation-skills/blob/c8ef8463f5a4a8aa35ff0c6c17f42e52bbf588a5/skills/map-animation/SKILL.md)),
vektör harita ([Teknik kaynak](https://github.com/iart-ai/map-animation-skills/blob/c8ef8463f5a4a8aa35ff0c6c17f42e52bbf588a5/skills/map-animation/references/vector-maps.md)).
