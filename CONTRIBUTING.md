# Katkı rehberi

1. Depoyu fork'la, `main`'den bir dal aç.
2. Değişikliği `creative-production-master/` içinde yap. Skill'in giriş noktası `SKILL.md`; yollar bu klasöre görelidir.
3. Bağımlılıkları kur ve test et:

   ```powershell
   cd creative-production-master
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe scripts\setup.py core browser --install
   .\.venv\Scripts\python.exe release-tests\smoke.py
   ```

   Render yolunu değiştirdiysen boş bir klasöre `scripts\demo.py` çalıştır ve `scripts\master.py verify` sonucunu PR açıklamasına ekle.
4. Node bağımlılıklarını değiştirdiysen `package-lock.json` dosyasını da gönder; kurulum `npm ci` ile kilit dosyasından yapılır.
5. `CHANGELOG.md` dosyasına bir satır ekle.

**Kurallar**

- `node_modules/`, `.venv/`, render çıktıları (`cache/`, `out/`) ve kişisel medya depoya girmez.
- Üçüncü taraf içerik eklerken lisansını `THIRD_PARTY.md` ve `sources.lock.json` içine yaz.
- API anahtarı, token veya kişisel yol commit etme.
- Platforma özgü düzeltmede hangi işletim sisteminde test ettiğini yaz.
