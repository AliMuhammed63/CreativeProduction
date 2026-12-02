# Ultra Motion After Effects

Kaynak: prvctice After Effects Agent Skill, MIT. Ortak proje için:

```bash
python3 scripts/studio.py ae-export /absolute/project
```

- JSX, medya kopyaları ve handoff.json `ae-handoff/` içinde oluşur.
- Klasörü AE'nin olduğu Windows/macOS makineye taşı. Boş AE projesinde build.jsx'i
  File → Scripts → Run Script File ile çalıştır. Çıktı yolu JSX'in konumundan çözülür.
- Exporter mevcut AE projesine yazmaz; dolu projeyi ve var olan AEP dosyasını reddeder.
- Starter: düzenlenebilir başlık, alan metinleri, sayaç, medya, çizilen rota, pin etiketleri.
- Starter AE aktarımında harita dolgusu ve zoom eşdeğerliği uygulanmadı; bunları
  gerçek AE katmanlarıyla native olarak ekle veya render edilmiş plate olarak al.
- graphicsFps/native kaynak dönüşümü desteklenmez ve reddedilir. Font adı AE PostScript
  adına eşit olmayabilir; metin katmanlarını yerel font ve Türkçe gliflerle doğrula.
- Otomatik macOS invocation veya Windows köprüsü bu CLI'da yok; kaynak referanstaki
  yöntem yalnız lisanslı uygulama ve mevcut host kontrolüyle ayrıca uygulanır.
- JSX oluşumu ≠ AEP kaydı ≠ render ≠ görsel onay. execution-status.json taze olmalı;
  AEP gerçek dosyası ve doğru kompozisyon ayrı okunmalı. Şüpheli script'i çalıştırma.
- Linux testinde AE yürütme NOT RUN; bunu başarıya yükseltme.

Orijinal iş akışı ([Teknik kaynak](https://github.com/prvctice/after-effects-agent-skill/blob/d918558a3e53648e47a008c971dfeb5718f9c6f2/skills/automating-after-effects-from-code/SKILL.md)),
otomasyon ayrıntısı ([Teknik kaynak](https://github.com/prvctice/after-effects-agent-skill/blob/d918558a3e53648e47a008c971dfeb5718f9c6f2/skills/automating-after-effects-from-code/references/automating-after-effects-from-code.md)).
