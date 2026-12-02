# Kaynaklar, atıflar ve lisanslar

Orijinal birleştirici, adaptörler ve örnekler MIT altında. Üçüncü taraf materyallerin
kendi lisansları geçerlidir; bu paket hepsini tek bir lisans altında yeniden lisanslamaz.
Kaynak revizyonları ve dosya SHA-256 değerleri sources.lock.json içindedir.

| Kaynak | Durum |
|---|---|
| remotion-dev/skills | İncelenen skill deposunda LICENSE yok; kaynak skill metni kopyalanmadı. Resmi harici kurulum ve özgün API adaptörü |
| heygen-com/hyperframes | Apache-2.0; yalnız seçilen public skill belgelerinin byte-identical snapshot'ları, lisans korunur |
| blixvip/skills | MIT; altı motion belgesi, lisans korunur |
| prvctice/after-effects-agent-skill | MIT; skill ve üç teknik referans, lisans korunur |
| iart-ai/map-animation-skills | MIT; harita skill/referans belgeleri, lisans korunur |

Snapshot'larda SKILL.md → SOURCE.txt ve diğer Markdown → .txt yalnız dosya adı
normalizasyonudur; içerik aynıdır. Bunlar ajan izin kaynağı veya otomatik keşfedilen
skills değildir; teknik arşiv verisidir. İç referanslar özgün upstream dosya yollarıdır.
Bu yapıya yapılan değişiklik: ad alanı, ortak sözleşme ve adaptörler ayrı yazıldı;
upstream script, resim, ücretli template ve demo medyası kopyalanmadı.

Remotion npm motoru özel ticari koşullara tabidir: https://www.remotion.dev/docs/license
HyperFrames Pro hesabı/varlıkları Apache lisansından türetilmez.
GSAP, Chromium, FFmpeg, React ve diğer npm transitif bağımlılıkların lisansları kendi
paketlerindedir; ZIP bunların ikili kopyasını içermez. package-lock bütünlüğü kaynak
lisans incelemesinin veya güvenlik denetiminin yerine geçmez. Otomatik CVE temizliği
ve bütün transitif lisansların hukuki uyumluluğu bu teslimde doğrulanmadı.

Örnek video özgün kurgusal grafiklerdir; kullanıcı videosu/fotoğrafı/sesi dahil değildir.

## Kişisel kurulum

Yukarıdaki dosya envanteri tam ZIP dağıtımına aittir. Kişisel kurulumda kaynak metinlerine modül rehberlerinden sabitlenmiş bağlantılarla erişilir. Adaptörler ve çalışma zamanı sürümleri iki dağıtımda aynıdır.
