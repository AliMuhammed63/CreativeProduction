# Ultra Motion Remotion

Kaynak: Remotion resmi Agent Skills; upstream dosyaları bu ZIP'e kopyalanmadı.
İncelenen bağımsız skill deposunda LICENSE bulunmadı; harici resmi kurulum yolunu koru.

```bash
npx skills add remotion-dev/skills
```

Bu ağ/kurulum adımı kullanıcı ortamında ayrıca yapılır. Paket çekirdeği kendi özgün
Remotion adaptörünü ve kilitlenmiş npm bağımlılıklarını kullanır. Runtime'ın ticari
lisansını kullanıcının kullanım biçimine göre kontrol et.

- Bütün animasyonu `useCurrentFrame()` üzerinden hesapla; timer ve rastgele zaman yok.
- Integer durationFrames ve fps ortak sözleşmenin sahibidir. Motor geçişi sahne sınırında yapılır.
- Başlık, kart, görsel/video, sayaç ve projeksiyonlu rota starter'da uygulanmıştır.
- graphicsFps opt-in'dir; varsayılan akıcı proje fps'si. Raster görüntünün düşük
  çözünürlüğü yeniden render ile düzelmez.
- `kind:native`, `nativeDir:native/scene-id` ile özgün entry.tsx ve özel React/SVG/WebGL
  sahnesi kullan. Native kaynağı ve varlıkları tek klasörde tut. node_modules ekleme.
- Dış medya/Google Fonts yerine yerel dosya kullan. Yeni native kaynakları çalıştırmadan incele.
- Özel 3B/motion blur/efektler host tarafından native projeye yazılır; starter'ın
  otomatik uyguladığı özellikler diye bildirme.

Resmi [skill rehberi](https://www.remotion.dev/docs/ai/skills),
[kaynak sürümü](https://github.com/remotion-dev/skills/tree/7e541aa4d7361dfaca0780a565a47307eb7bdfbb).
Native Remotion renderi bu geliştirme ortamında sistem arabirimi sorgusu hatasıyla
engellendi; derleme geçti, native render PASS değildir. Tam test durumu ana rapordadır.
