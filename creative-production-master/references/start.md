# Başlangıç

Skill, GitHub deposundaki `creative-production-master/` klasörüdür. Depoyu klonla veya ZIP olarak indir; aşağıdaki tablodan platformuna göre yerleştir.

| Platform | Uygulama |
|---|---|
| ChatGPT Work | Kişisel Skills listesinde Creative Production Master'ı seç ve hedefini yaz. Mevcut yürütücüyü doctor ile kontrol et. |
| Claude (claude.ai) | `creative-production-master/` klasörünü tek başına ZIP'le (ZIP'in kökünde bu klasör olmalı). Ayarlar → Özelleştirme → Skills → Upload a skill ile yükle. Kod yürütmeyi etkinleştir. |
| Claude Code | Tüm projeler için `~/.claude/skills/creative-production-master`, tek proje için `.claude/skills/creative-production-master` içine kopyala. Yeni oturumda listede görünür. |
| Codex | Projede .agents/skills/creative-production-master içine koy. |
| Diğer ajanlar | Agent Skills standardı varsa klasörü yükle. Aksi hâlde SKILL.md’yi yönerge olarak ver, araç çalıştırma yetkili yerel host veya MCP ile sağlansın. |

[Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Codex Skills](https://developers.openai.com/codex/skills) · [Agent Skills](https://agentskills.io/specification)

## Tek doğal dil komutu

“Creative Production Master ile hayalî bir tasarım atölyesini tanıtan 15 saniyelik Türkçe dikey reklam üret. Kâğıdın lambaya dönüşmesini göster. Özgün ses, altyazı, MP4 ve düzenlenebilir kaynaklar teslim et.”

Ajan fikri yorumlar ve kaynakları yazar. Bağımsız CLI, hazırlanmış manifestten render alır. Bu iki yol farklı girdiler kabul eder.

## Windows 11 ve yerel geliştirme

Python 3.11+, tarayıcı motorları için Node.js 22+ ve Chrome/Chromium gerekir. Önce skill klasörüne gir. PowerShell örneği aşağıdadır. Linux/macOS'ta py -3 yerine python3 kullan.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe scripts/setup.py core 3d browser --install
.\.venv\Scripts\python.exe scripts/master.py doctor
.\.venv\Scripts\python.exe scripts/demo.py $HOME\Videos\Eksen
```

İlk kurulumda Winget veya işletim sistemi paket yöneticisi sistem izni isteyebilir. Windows'ta winget ile kurulan FFmpeg ve Blender PATH'te olmasa da otomatik bulunur; Chrome yoksa Edge kullanılır. Gerekirse `CREATIVE_BLENDER` ve `CREATIVE_BROWSER` ile tam yol ver. Python 3.12 önerilir (ses profilinin tekerlek paketleri 3.14'te eksik olabilir). Demo boş bir proje klasörü ister. Tarayıcı programı, Node bağımlılıkları ve Blender ZIP'e gömülü değildir. Kilit dosyalarıyla kurulurlar veya sistemden kullanılırlar. Çevrimdışı makine için aynı işletim sistemi/mimariye ait bağımlılıkları önceden indir.

**Profiller** — core Pillow ve FFmpeg; 3d Blender; browser iki kilitli JS ortamı; speech Piper ve Faster Whisper; mcp Python MCP; editorial OpenTimelineIO. --install olmadan planlanan komutları gösterir. Rhubarb ve ses modelleri ayrı kurulmalıdır. Windows’ta .blend içindeki dış dokuları paketle. Uzun renderlara geçmeden önce kendi Ryzen 7 5700U sisteminde temsili 12–24 kareyi ölç; CPU süresi sahneye bağlıdır.

**Yerel MCP** — stdio istemcisinde tam Python yolu, scripts/mcp_server.py ve CREATIVE_PROJECTS ortam değişkeni kullan. Örnek yapılandırma:

```json
{"mcpServers":{"creative-production":{"command":"C:\\Studio\\venv\\Scripts\\python.exe","args":["C:\\Studio\\creative-production-master\\scripts\\mcp_server.py"],"env":{"CREATIVE_PROJECTS":"C:\\Studio\\Projects"}}}}
```

Her proje Projects altında bir alt dizindir. plan_project, render_project, verify_delivery araçları vardır. MCP render yerel veri odaklı sahneleri ve dahili prosedürel Blender örneğini yürütür. Özel çalıştırılabilir TSX/HTML ve kullanıcı .blend dosyaları yerel master.py yolunu kullanır.
