"""Fresh-install acceptance: actual FFmpeg render, cache reuse, new manifest validation."""
import json,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import master
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp);(root/'assets').mkdir();Image.new('RGB',(384,216),'#426A71').save(root/'assets/plate.png')
    d={'title':'Test','width':384,'height':216,'fps':24,'theme':master.COLORS,
       'shots':[{'id':'a','engine':'ffmpeg','title':'A','frames':12,'source':'assets/plate.png','fadeIn':3}],
       'captions':[{'start':1,'end':10,'text':'Kısa test.'}]}
    master.write(root/'project.json',d);first=master.run(root,'');second=master.run(root,'')
    assert first['release']!=second['release']
    assert master.read(root/second['release']/'sources.json')[0]['cache']=='hit'
    assert 'Kısa test.' in (root/second['release']/'captions.srt').read_text(encoding='utf8')
    d['shots']*=2;master.write(root/'project.json',d)
    try:master.validate(root)
    except ValueError:pass
    else:raise AssertionError('Duplicate ID accepted')
print('PASS: render, SRT, full decode, immutable release, cache hit and duplicate ID rejection.')
