"""Check the shelf line in both Cycles renders and exported rest meshes."""
import json
import sys
from pathlib import Path

from PIL import Image

from stance import poses


def check(name):
    png = Path('build/masters', name + '.png')
    glb = Path('build/live/Violet/scalable/apps', name + '.glb').read_bytes()
    length = int.from_bytes(glb[12:16], 'little')
    doc = json.loads(glb[20:20 + length])
    positions = doc['meshes'][0]['primitives'][0]['attributes']['POSITION']
    bounds = doc['accessors'][positions]
    mesh_pad = (0.5 + bounds['min'][1]) * 76
    with Image.open(png) as im:
        alpha = im.getchannel('A').point(lambda a: 255 if a > 48 else 0)
        left, top, right, bottom = alpha.getbbox()
        raster_pad = (1 - bottom / im.height) * 76
        assert min(left, top, im.width - right, im.height - bottom) > 0, 'clipped'
    target = poses[name][2]
    for kind, pad in [('mesh', mesh_pad), ('render', raster_pad)]:
        assert abs(pad - target) < .75, f'{kind} padding {pad:.2f}, expected {target}'
    assert png.read_bytes() in glb, 'stale mesh texture'


if __name__ == '__main__':
    names = sys.argv[1:] or poses
    failures = []
    for name in names:
        try:
            check(name)
        except AssertionError as error:
            failures.append(f'{name} {error}')
    if failures:
        sys.exit('\n'.join(failures))
    print(f'Checked {len(names)} shelf positions and embedded textures')
