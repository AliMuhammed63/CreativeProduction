# Ultra Motion HyperFrames

Kaynak: HyperFrames Apache-2.0 public skill dokümantasyonu. Runtime 0.9.45.
Ortak scene JSON'u → yerel index.html + GSAP → resmi yerel CLI render.

- Root data-composition-id / data-width / data-height / data-duration / data-fps taşısın.
- Timeline paused kurulsun ve `window.__timelines[id]` içine kaydedilsin.
- Timed clip görünürlüğünü motor yönetsin; çocukta opacity/transform animasyonu yap.
- Yerel GSAP dosyası kullan; render sırasında CDN veya yazı tipi indirmesine bağımlı olma.
- `graphicsFps` düşük hız bu adaptörde uygulanmadı; doğrulama reddeder.
- `kind:native`, `nativeDir:native/scene-id` özel index.html projesi içindir.
  İleri shader/3B/transition özelliklerini native HTML'de üret, CLI üzerinden doğrula.
- Pro reverse/style-sampling başlatma, oturum/kredi varsayma, ücretli şablonları ZIP'e alma.
  Yerel `inspect` komutu yalnız metadata/kare/kesme adayı çıkarır; Pro reverse eşdeğeri değildir.
- Sonuç yoksa başarı yazma; native render logu ve gerçek dosyayı kontrol et.

Teknik kaynaklar:
çekirdek ([Teknik kaynak](https://github.com/heygen-com/hyperframes/blob/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee/skills/hyperframes/SKILL.md)),
CLI ([Teknik kaynak](https://github.com/heygen-com/hyperframes/blob/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee/skills/hyperframes-cli/SKILL.md)),
Pro reverse sınırı ([Teknik kaynak](https://github.com/heygen-com/hyperframes/blob/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee/skills/reverse-any-video/SKILL.md)).
Ücretli özellikler bu pakette çağrılmaz.
