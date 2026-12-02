# Otonom çalışma planı

| Aşama | Sorumlu | Çıktı | Kabul ölçütü |
|---|---|---|---|
| Hedef ve araştırma | Yönetmen ve araştırmacı | brief.json, direction.md, kaynak/hak kayıtları | Tek mesaj, izleyici, platform ve kanıtlı iddialar belirlenmiş |
| Senaryo ve animatik | Senarist ve storyboard sanatçısı | storyboard.json; ses metni ve shot ID listesi | Her planın amacı, eylemi, fark edilecek değişim, ses ve kare sayısı var |
| Görsel geliştirme | Sanat ve teknik yönetmen | Malzeme ve ışık testi, ekran grid’i, kaynak dosyaları | Silüet, kontrast ve tipografi hedef gösterimde okunuyor |
| Plan üretimi | 3B, kompozit, UI ve veri ekipleri | .blend, TSX, HTML, grafik veri dosyası veya çekim | Temsilî plan kendi motorunda gerçekten render edilmiş |
| Ses | Ses tasarımcısı | sound.md, diyalog, müzik, foley ve gerekiyorsa ağız ipuçları | Stem'ler aynı zaman çizelgesine oturuyor; kelimeler anlaşılır |
| Kurgu ve post | Kurgucu | project.json, final dosya, bağımsız alt yazı, editör devri | FPS, süre, renk, ses, kare sayısı doğrulanmış |
| Nihai inceleme | Görüntü/ses yazarından ayrı incelemeci | review.md, teslim hash’i, sorunlu kare ve düzeltme kaydı | Hem teknik QC hem brief karşılığı incelenmiş |

## Prodüksiyon türüne göre kararı değiştir

- **Ürün reklamı.** Ürün vaadini doğrulayan bir hero plan tasarla. Ürünün gerçek oranlarını koru. Silüet için rim ışığı, yüzey için geniş yumuşak ışık kullan; ayrı malzeme örnekleriyle test et. Kamera odağı ve hareketi bir işlevi açıklasın. Varsayılan demo objesini farklı ürün diye gösterme.
- **Belgesel.** Anlatıcı, doğrudan alıntı, arşiv görüntüsü ve canlandırma kaydını ayır. Alıntı ve B-roll için tarih ve kaynak zamanı tut. Mekânı doğrulanmamış bir görüntüyle temsil etme. Dijital canlandırmayı izleyiciye anlaşılır kıl.
- **Eğitim ve grafik.** Bir plan bir dönüşümü göstersin. Veri tablosunda birim, dönem, kapsam ve payda kayıtlı olsun. Son karedeki sayı kaynak tablodan yeniden hesaplanabilsin. Hareketin dikkat çektiği öğe anlatıcının söylediği kavram olsun.
- **UI/UX.** Gerçek başlangıç ve bitiş durumunu belirle. Önce imlecin hedefini, sonra durum değişimini, sonra geri bildirimi göster. Native HTML/React kaynağını ve yerel fontları sakla. Aynı animasyonda rastgele CSS zamanına güvenme.
- **VFX ve CGI.** Plate'in lensi ve ufku ile 3B kamerayı eşleştir. Temas gölgesi, yansıma ve hareket bulanıklığını izole kontrol et. Çok kanallı EXR, premultiplied alpha veya ACES isteniyorsa kaynak kompozisyonu o formatta bitirip ayrıca SDR inceleme kopyası ver. 8-bit dağıtım kopyasından kayıp veriyi çıkaramazsın.
- **Dikey reklam.** Sesi kapalı ilk bakışta anlatı anlaşılır olmalı. 9:16 için tasarımı yeniden kadrajla; yüzleri, altyazıyı ve çağrıyı platform düğmelerinin dışında tut. 16:9 varyantında kendi yerleşimini üret.

## Modüller, hatalar ve hafıza

Host ajanı özgün metni, native kaynakları ve dış araç işlerini üretir; deterministik yürütücü sahne sırası, kare zamanı, cache, miks ve teslimden sorumludur. Aynı projeye eşzamanlı iki render yazamaz. Her paralel uzmana ayrı klasör/shot ID ver. Ebeveyn görevleri direction → storyboard → picture ve sound → review şeklindedir. Gerçek iş teslimlerini scripts/workflow.py PROJE complete direction gibi kaydet. Yenilenen ebeveyn hash’i çocuk görevin kabulünü geçersiz kılar. Veri, rig veya medya değişikliğinde revizyon notu ve yeniden yapılan test yer alsın.

İnceleme tekrarında birebir aynı komutu çalıştır. Kısa kaynak görüntüsü, bozuk ses, eksik font veya kamera varsa plan kaynağını düzelt. Tarayıcı motoru başlamazsa çalışan Chrome yürütülebiliri ile tek planı dene. Araç değişimi kaliteyi veya düzenlenebilirliği etkiliyorsa açıkla. İlk başarılı sürüm korunur. Bir deneyden proje geneline kural çıkarmadan önce kısa bir regresyon sahnesini sabitle, önceki ve yeni sonuçları karşılaştır, sürüm ve kurulum kilidini birlikte güncelle.
