"""Test GTK, live icon aliases, Plasma layers, desktop directories and KDE plugins."""
from pathlib import Path
import json,os,re,sys
import gi
gi.require_version('Gtk','3.0')
from gi.repository import Gtk
import xml.etree.ElementTree as ET
from PyQt5.QtGui import QImage,QGuiApplication
from PyQt5.QtCore import Qt,QRectF
from panel_icons import atlases
from inventory import data
from series import levels,signals
from pack import build
installed='--installed' in sys.argv
share=data if installed else (build/'share').resolve()
base=share/'icons/Violet'
names=json.loads((build/'icons.json').read_text())
theme=Gtk.IconTheme.get_default() if installed else Gtk.IconTheme.new()
if installed:
    assert Gtk.Settings.get_default().get_property('gtk-icon-theme-name')=='Violet'
else:
    theme.prepend_search_path(str(share/'icons'))
    theme.set_custom_theme('Violet')
bad=[]
sizes=[16,22,24,32,48,64,96,128,256,384]
for name in names:
    for n in sizes:
        icon=theme.lookup_icon(name,n,0)
        expected=base/f'{n}x{n}/apps'/(name+'.png')
        if not icon or not icon.get_filename() or Path(icon.get_filename()).resolve()!=expected.resolve():bad.append((name,n,icon.get_filename() if icon else None))
print('GTK',len(names)*len(sizes),'lookups, differences',len(bad),bad[:4],flush=True)
assert not bad
if installed:
    all_live=names.copy()
    for model in set(names.values()):assert all_live.setdefault(model,model)==model
    for key,model in all_live.items():
        resolved=base/'scalable/apps'/(key+'.glb')
        assert resolved.resolve(strict=True)==base/'scalable/apps'/(model+'.glb'),key
    print('3D names',len(all_live))
needed=set()
for path in ['desktop-directories/*.directory','kservices5/*.desktop','kservices5/ServiceMenus/*.desktop','kio/servicemenus/*.desktop','plasma/plasmoids/*/metadata.json']:
    for f in Path('/usr/share').glob(path):
        if f.suffix=='.json':needed.add(json.loads(f.read_text()).get('KPlugin',{}).get('Icon'))
        else:needed.update(re.findall('^Icon=(.+)$',f.read_text(),re.M))
# Qt 5 embeds the KPlugin metadata as CBOR short text strings.
for p in Path('/usr/lib').glob('*/qt5/plugins/plasma/kcms/*/*.so'):
    a=re.search(b'dIcon([\x61-\x78])',p.read_bytes())
    if not a:continue
    length=a[1][0]-96
    raw=a.string[a.end():]
    if length==24:length=raw[0];raw=raw[1:]
    needed.add(raw[:length].decode())
needed.discard(None)
print('KDE integration requests',len(needed),'unmapped',sorted(needed-names.keys()))
assert needed<=names.keys()
cache=Path.home()/'.cache/icon-cache.kcache'
if cache.is_file():
    seen={a.decode() for a in re.findall(rb'\$kico_([a-zA-Z0-9._+-]+)_\d+@',cache.read_bytes())}
    print('Recent KDE cache',len(seen),'unmapped',sorted(seen-names.keys())[:50])
app=QGuiApplication([])
groups=atlases()
renders={}
for group,icons in groups.items():
    path=share/'plasma/desktoptheme/Violet/icons'/(group+'.svg')
    doc=ET.parse(path)
    atlas=QImage(str(path))
    assert not atlas.isNull(),path
    for name in icons:
        el=doc.find(f".//*[@id='{name}']")
        assert el is not None,name
        image=el[0].attrib
        im=atlas.copy(*(int(image[k]) for k in ('x','y','width','height'))).scaled(48,48,Qt.KeepAspectRatio,Qt.SmoothTransformation).convertToFormat(QImage.Format_ARGB32_Premultiplied)
        pixels=im.constBits().asstring(im.byteCount())
        assert any(pixels[3::4]),name
        renders[name]=pixels
for keys in [[f'Fill{x}' for x in levels],*[['network-'+kind+'-'+str(n)+suffix for n in signals] for kind in ['wireless','mobile'] for suffix in ['','-locked']],['audio-volume-'+x for x in ['muted','low','medium','high']]]:
    assert len({renders[x] for x in keys})==len(keys),keys
print(len(groups),'Plasma atlases,',sum(map(len,groups.values())),'layers, states distinct')
