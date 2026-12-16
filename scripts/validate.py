from pathlib import Path
import re, json, xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
for p in (R/'config').glob('*.json'):json.loads(p.read_text())
for p in (R/'assets').rglob('*.svg'):
 root=ET.parse(p).getroot()
 assert root.tag.endswith('svg'),p
 for el in root.iter():
  assert not el.tag.endswith('script'),p
  assert not any(k.lower().startswith('on') for k in el.attrib),p
readme=(R/'README.md').read_text()
for src in re.findall(r'(?:src|srcset)="([^"]+)"',readme):
 assert src.startswith('https://') or (R/src).is_file(),src
assert 'its-sarthak-27' in readme
print('PASS: JSON, SVG XML, local README asset paths and username')
