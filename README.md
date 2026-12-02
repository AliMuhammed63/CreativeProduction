# Creative Production Master

**Tek bir hedef cümlesinden yayına hazır video üreten yapay zekâ skill'i.**
Brief → senaryo → storyboard → sahne kaynakları → render → kalite kontrol → teslim zincirini ajanın kendisi yürütür. Blender, HyperFrames, Remotion, Motion Canvas ve FFmpeg motorlarını tek zaman çizelgesinde birleştirir; MP4, SRT/VTT altyazı, düzenlenebilir kaynak dosyaları ve ölçüm raporu teslim eder.

> English summary at the bottom.

```
"Creative Production Master ile ahtapotun üç kalbini anlatan 15 saniyelik Türkçe dikey video üret."
```

## Ne yapar?

| Aşama | Çıktı |
|---|---|
| Brief ve araştırma | `brief.json`: amaç, izleyici, format, kabul ölçütleri, kaynaklı iddialar |
| Yön ve storyboard | `direction.md`, `storyboard.json`: plan başına amaç, eylem, değişim, ses |
| Sahne üretimi | Motor başına native kaynak: `.blend`, HTML+GSAP, Motion Canvas TSX, Remotion React |
| Render | Sahne cache'i, tek zaman çizelgesi, 48 kHz ses miksi, değişmez sürüm klasörü |
| Kalite kontrol | Boyut, FPS, kare sayısı, süre, codec, BT.709, ses, LUFS, true peak, tam decode |
| Teslim | `final.mp4`, `captions.srt`, `captions.vtt`, `qc.json`, `timeline.json`, plan kareleri |

**Motorlar:** Blender Cycles (3B ürün/CGI), HyperFrames (HTML+GSAP tipografi), Motion Canvas (açıklayıcı animasyon), Remotion (React UI/grafik), FFmpeg (çekim, kurgu, kodlama). Ek post-prodüksiyon: WebM, ProRes 422 HQ, OTIO, Piper TTS, Faster Whisper, Rhubarb.

## Kurulum

### 1. Skill'i indir

```powershell
git clone https://github.com/AliMuhammed63/CreativeProduction.git
```

Skill klasörü: `CreativeProduction/creative-production-master/`

### 2. Platformuna yerleştir

| Platform | Yapılacak |
|---|---|
| **Claude Code** | Klasörü `~/.claude/skills/creative-production-master` (tüm projeler) veya projede `.claude/skills/creative-production-master` içine kopyala. Yeni oturum aç. |
| **Claude (claude.ai)** | Klasörü ZIP'le (aşağıdaki komut). Ayarlar → Özelleştirme → Skills → Upload a skill. Kod yürütmeyi aç. |
| **Codex** | Projede `.agents/skills/creative-production-master` içine kopyala. |
| **Diğer ajanlar** | [Agent Skills](https://agentskills.io/specification) destekliyorsa klasörü yükle; yoksa `SKILL.md` içeriğini sistem yönergesi olarak ver. |

Windows'ta Claude Code için kopyalama:

```powershell
Copy-Item -Recurse CreativeProduction\creative-production-master "$HOME\.claude\skills\creative-production-master"
```

claude.ai için ZIP:

```powershell
Compress-Archive -Path CreativeProduction\creative-production-master -DestinationPath creative-production-master.zip
```

### 3. Bağımlılıklar (render için)

Gerekenler: **Python 3.11+** (3.12 önerilir), **Node.js 22+**, **FFmpeg**, **Chrome/Chromium/Edge**; 3B için **Blender 4.3+**. Skill klasörü içinde:

**Windows (PowerShell):**

```powershell
cd "$HOME\.claude\skills\creative-production-master"
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe scripts\setup.py core 3d browser --install
.\.venv\Scripts\python.exe scripts\master.py doctor
```

**macOS / Linux:**

```bash
cd ~/.claude/skills/creative-production-master
python3 -m venv .venv
.venv/bin/python scripts/setup.py core 3d browser --install
.venv/bin/python scripts/master.py doctor
```

`setup.py` profilleri: `core` (Pillow, FFmpeg), `3d` (Blender), `browser` (iki kilitli Node ortamı), `speech` (Piper, Faster Whisper), `mcp` (Python MCP), `editorial` (OpenTimelineIO). `--install` olmadan yalnız çalışacak komutları yazdırır. Windows'ta winget ile kurulan FFmpeg ve Blender PATH'te olmasa da bulunur; tarayıcı olarak Chrome, yoksa Edge seçilir. Elle yol vermek için `CREATIVE_BROWSER` ve `CREATIVE_BLENDER` ortam değişkenlerini kullan.

### 4. Kurulumu doğrula

```powershell
.\.venv\Scripts\python.exe release-tests\smoke.py
.\.venv\Scripts\python.exe scripts\demo.py "$HOME\Videos\Eksen"
```

`smoke.py` yalnız FFmpeg ve Pillow ile hızlı testtir. `demo.py` beş motoru birlikte kullanan 8,5 saniyelik özgün "Eksen" filmini boş bir klasöre üretir; sonuç `out/current.json` içindeki sürüm klasöründedir.

## Kullanım

Ajan kullanımında doğal dilde hedef yazman yeterli; skill brief, sahne ve render adımlarını kendisi yürütür. Elle kullanım:

| Komut | İş |
|---|---|
| `scripts/master.py doctor` | Araçları ve bulunan yolları listeler |
| `scripts/master.py start PROJE "HEDEF"` | Boş proje açar (`brief.json`, `assets/`, `native/`) |
| `scripts/master.py plan PROJE` | `project.json`'u doğrular, sahne zamanlarını verir |
| `scripts/master.py run PROJE` | Render alır; değişmeyen sahneler cache'ten gelir |
| `scripts/master.py verify PROJE` | Son teslimi yeniden açıp tüm QC'yi tekrarlar |
| `scripts/workflow.py PROJE complete ROL` | direction → storyboard → picture/sound → review devrini kaydeder |
| `scripts/post.py webm\|prores\|otio\|tts\|transcribe\|visemes` | Post-prodüksiyon çıktıları |

Örnek `project.json`:

```json
{"title":"Atölye","width":1080,"height":1920,"fps":30,
 "theme":{"bg":"#182B30","fg":"#FFF1DC","accent":"#DD975E"},
 "shots":[
  {"id":"giris","engine":"hyperframes","title":"Başlık","frames":90,"native":"native/giris"},
  {"id":"anlatim","engine":"motion-canvas","title":"Diyagram","frames":150,"native":"native/anlatim"},
  {"id":"urun","engine":"blender","title":"Ürün","source":"assets/urun.blend","frames":72,"samples":48}],
 "audio":[{"path":"assets/muzik.wav","start":0,"gain":1}],
 "captions":[{"start":0,"end":86,"text":"İlk altyazı."}],
 "maxTruePeak":-1}
```

Tüm alanlar: [references/manifest.md](creative-production-master/references/manifest.md).

### Yerel MCP sunucusu

`setup.py mcp --install` sonrası MCP istemcine ekle:

```json
{"mcpServers":{"creative-production":{
  "command":"C:\\Users\\KULLANICI\\.claude\\skills\\creative-production-master\\.venv\\Scripts\\python.exe",
  "args":["C:\\Users\\KULLANICI\\.claude\\skills\\creative-production-master\\scripts\\mcp_server.py"],
  "env":{"CREATIVE_PROJECTS":"C:\\Users\\KULLANICI\\Videos\\Projeler"}}}}
```

Araçlar: `plan_project`, `render_project`, `verify_delivery`. MCP yalnız veri odaklı sahneleri render eder; özel TSX/HTML ve `.blend` kaynakları `master.py run` ile çalıştırılır.

## Depo yapısı

```
creative-production-master/
├── SKILL.md                 # Ajan yönergesi (giriş noktası)
├── agents/openai.yaml       # Codex arayüz tanımı
├── scripts/                 # master, demo, setup, workflow, post, mcp_server, studio, orbit, offline, discover
├── browser/                 # Motion Canvas + Remotion Web Renderer (Vite, Puppeteer), kilitli
├── runtime/                 # HyperFrames + Remotion sunucu renderer, kilitli
├── references/              # Kurulum, üretim planı, manifest, araç araştırması, test raporu
├── modules/                 # AE, tasarım, HyperFrames, harita, Remotion rehberleri
├── assets/templates/        # After Effects JSX ve Remotion giriş şablonları
├── schemas/                 # Gelişmiş studio modülü için JSON şeması
├── release-tests/           # smoke.py ve ölçüm kayıtları
├── LICENSE, THIRD_PARTY.md, sources.lock.json
```

## Sınırlar

- Kabul testleri Linux ve Windows 11'de yapıldı; macOS'ta uçtan uca test yok. Ayrıntı: [test raporu](creative-production-master/references/test-report.md).
- Ses profili modelleri (Piper sesleri, Whisper modelleri) ve Rhubarb ayrı indirilir.
- After Effects, ComfyUI, Natron, HDR/ACES ve topluluk Blender MCP için native kabul testi yoktur.
- Uzun ve yüksek çözünürlüklü renderlarda süre sahneye ve donanıma bağlıdır; önce 12–24 karelik temsilî ölçüm al.
- Remotion npm paketi kendi ticari lisans koşullarına tabidir: <https://www.remotion.dev/docs/license>.

## Lisans

Skill kodu ve belgeleri MIT ([LICENSE](LICENSE), [skill LICENSE](creative-production-master/LICENSE)). Üçüncü taraf kaynaklar kendi lisanslarını korur: [THIRD_PARTY.md](creative-production-master/THIRD_PARTY.md). Katkı: [CONTRIBUTING.md](CONTRIBUTING.md). Değişiklikler: [CHANGELOG.md](CHANGELOG.md).

---

## English summary

**Creative Production Master** is an agent skill that turns one goal sentence into a delivered video: brief, script, storyboard, native scene sources, multi-engine render (Blender, HyperFrames, Remotion, Motion Canvas, FFmpeg), automated QC (frames, fps, codec, BT.709, loudness, true peak, full decode) and delivery (MP4, SRT/VTT, editable sources).

**Install:** clone this repo and copy `creative-production-master/` to `~/.claude/skills/` (Claude Code), `.agents/skills/` (Codex), or zip the folder and upload it in claude.ai → Settings → Customize → Skills → Upload a skill. For rendering, run `scripts/setup.py core 3d browser --install` inside a Python 3.12 venv, then `scripts/master.py doctor` and `release-tests/smoke.py`. Requires Python 3.11+, Node 22+, FFmpeg, Chrome/Chromium/Edge, and Blender 4.3+ for 3D. Documentation is in Turkish; command names and the manifest format are language-neutral.
