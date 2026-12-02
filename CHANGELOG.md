# Değişiklik günlüğü

## 1.1.0 · 2026-12-02

Windows 11 uyumluluğu ve GitHub dağıtımı.

- `scripts/master.py`: `tool()` yardımcısı eklendi. Blender ve tarayıcı sırasıyla ortam değişkeninden (`CREATIVE_BLENDER`, `CREATIVE_BROWSER`), PATH'ten ve bilinen Windows kurulum klasörlerinden bulunur. Önceden Windows'ta Chrome/Edge ve winget ile kurulan Blender bulunamıyordu.
- `scripts/master.py`: winget'in `WinGet\Links` klasörü PATH'e eklenir. FFmpeg kurulduktan sonra yeni terminal gerekmez.
- `scripts/master.py doctor`: Blender ve tarayıcının bulunan tam yolunu gösterir.
- `scripts/master.py`, `scripts/offline.py`: Türkçe karakterli JSON ve konsol çıktısı için UTF-8 zorunlu kılındı (Windows cp1252 hatası).
- `scripts/demo.py`, `scripts/setup.py`: aynı araç bulucuyu kullanır. `setup.py`, PATH dışında kurulu Blender'ı yeniden kurmaya çalışmaz.
- `SKILL.md`: `workflow.py` yolları `scripts/workflow.py` olarak düzeltildi, Windows notu eklendi.
- `references/start.md`: GitHub kurulumu, claude.ai ZIP yükleme ve Python 3.12 önerisi.
- `references/test-report.md`: Windows 11 kabul testi sonuçları.
- `references/upstream/index.md`: erişilemeyen özel bağlantı kaldırıldı; pakette upstream belge anlık görüntüsü bulunmadığı belirtildi.
- Depo kökü: README, CONTRIBUTING, CHANGELOG, .gitignore.

## 1.0.0 · 2026-12-01

İlk dağıtım (ZIP): beş motorlu yürütücü, manifest sözleşmesi, studio modülü, MCP sunucusu, post-prodüksiyon araçları, Linux kabul testi.
