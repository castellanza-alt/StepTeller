#!/usr/bin/env python3
"""Checks the app icon (`App/AppIcon.icon`, Icon Composer): valid JSON, every referenced image exists,
PNGs are 1024×1024. Xcode derives the App Store and iOS 17–18 images from it.
`App/AppIconNatale.icon`, the name iOS remembers from 1.x (T-064), must be the same drawing, file by file."""
import json
import re
import struct
from pathlib import Path

icon = Path(__file__).resolve().parents[1] / 'App/AppIcon.icon'
doc = json.loads((icon / 'icon.json').read_text())
names = set()
for g in doc['groups']:
    for layer in g['layers']:
        if 'image-name' in layer:
            names.add(layer['image-name'])
        names.update(spec['value'] for spec in layer.get('image-name-specializations', []))
assert names, 'Nessun livello nell\'icona'
for name in sorted(names):
    path = icon / 'Assets' / name
    assert path.exists(), f'Manca {name}'
    if name.endswith('.png'):
        data = path.read_bytes()
        assert data[:8] == b'\x89PNG\r\n\x1a\n', f'{name}: non è un PNG'
        w, h = struct.unpack('!2I', data[16:24])
        assert (w, h) == (1024, 1024), f'{name}: {w}x{h}, serve 1024x1024'
    print('ok', name)
print('Icona valida:', icon.name)

def files(folder):
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob('*') if p.is_file() and p.name != '.DS_Store'}

old = icon.with_name('AppIconNatale.icon')
assert files(old) == files(icon), f'{old.name} deve essere uguale a {icon.name}: copiala di nuovo'
root = icon.parents[1]
# in the app target, right after the primary icon, and not commented out
wanted = r'^ +ASSETCATALOG_COMPILER_APPICON_NAME: AppIcon\n(?: +#.*\n)* +ASSETCATALOG_COMPILER_ALTERNATE_APPICON_NAMES: AppIconNatale$'
assert re.search(wanted, (root / 'project.yml').read_text(encoding='utf-8'), re.M), 'project.yml: manca AppIconNatale'
for swift in [*(root / 'App').rglob('*.swift'), *(root / 'Shared').rglob('*.swift')]:
    assert 'setAlternateIconName(' not in swift.read_text(encoding='utf-8'), f'{swift.name}: niente setAlternateIconName (README, «Icona»)'
print('Uguale:', old.name)
