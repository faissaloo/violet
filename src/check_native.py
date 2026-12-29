"""Inspect staged or installed icons using Qt's desktop theme resolver."""
import sys,os, json, xml.etree.ElementTree as ET
from pathlib import Path
from inventory import entries, data
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon,QImage,QPalette
from PyQt5.QtCore import QSize
installed='--installed' in sys.argv
root=data if installed else Path('build/share').resolve()
app=QApplication([])
if not installed:
    QIcon.setThemeSearchPaths([str(root/'icons')]+QIcon.themeSearchPaths())
    QIcon.setThemeName('Violet')
print('Theme',QIcon.themeName(),'style',app.style().objectName(),'background',app.palette().color(QPalette.Window).name(),flush=True)
assert QIcon.themeName()=='Violet'
if installed:assert app.palette().color(QPalette.Window).name()=='#42434c'
for folder in ['aurorae/themes/Violet','plasma/desktoptheme/Violet']:
    for p in (root/folder).rglob('*.svg'):
        doc=ET.parse(p)
        ids=[node.attrib['id'] for node in doc.iter() if 'id' in node.attrib]
        assert len(set(ids))==len(ids)
        assert not QImage(str(p)).isNull(),p
if '--widgets' in sys.argv:
    assert app.style().objectName().lower() == 'violet'
    decoration = root / 'aurorae/themes/Violet/decoration.svg'
    svg = ET.parse(decoration)
    image = QImage(str(decoration))
    for state in ('', 'inactive-'):
        for part in (f'decoration-{state}top', f'decoration-maximized-{state}center'):
            group = svg.find(f".//*[@id='{part}']")
            assert group is not None, part
            face = group[0].attrib
            x = int(face['x']) + int(face['width']) // 2
            edges = [image.pixelColor(x, y).name() for y in (0, 1, 34, 35)]
            assert edges == ['#a2a3af', '#696a77', '#272831', '#0c0c13'], (part, edges)
models=json.loads(Path('build/icons.json').read_text())
base=root/'icons/Violet'
rows=json.loads(Path('build/plan.json').read_text())
if installed:
    current={e['id']:e for e in entries()}
    for r in rows:
        a=current[r['id']]
        assert a['icon']==r['target'],(a['id'],a['icon'],r['target'])
        assert a['actions']==r['actions'],a['id']
bad=[]
for name,model in models.items():
    icon=QIcon.fromTheme(name)
    if icon.isNull():bad.append((name,'absent'));continue
    for size in ((22,64) if '--quick' in sys.argv else (16,22,24,32,48,64,96,128,256,384)):
        f=base/f'{size}x{size}/apps'/(name+'.png')
        result=icon.pixmap(QSize(size,size)).toImage()
        expected=QImage(str(f))
        if result.convertToFormat(QImage.Format_ARGB32_Premultiplied)!=expected.convertToFormat(QImage.Format_ARGB32_Premultiplied):
            bad.append((name,size))
for d in base.glob('*x*/apps'):
    assert all((d/(name+'.png')).is_file() for name in models),d
print(len(models),'names',len(set(models.values())),'models',len(rows),'entries',len(bad),'lookup differences',bad[:12])
assert not bad
