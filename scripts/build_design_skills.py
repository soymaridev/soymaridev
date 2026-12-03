"""Generate responsive design skill cards for the GitHub profile."""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'v7'
GROUPS = [
    ('Diseño UI/UX', ['Sistemas de diseño', 'Diseño responsive', 'Wireframing',
                     'Prototipado interactivo', 'Diseño de interfaces', 'Diseño de componentes']),
    ('Diseño gráfico', ['Identidad visual', 'Diseño de logotipos', 'Diseño de iconografía',
                       'Diseño de piezas digitales', 'Diseño para redes sociales', 'Diseño editorial',
                       'Composición visual', 'Tipografía', 'Diseño de presentaciones']),
]

def card(title, labels, width, font):
    # Conservative glyph widths leave breathing room around every label.
    pad, gap, chip_h = 28, 12, font + 26
    x, y = pad, 88
    elements = [f'<text x="{pad}" y="49" fill="#F1EFF6" font-size="{font+8}" font-weight="600">{title}</text>']
    for label in labels:
        chip_w = round(len(label) * font * .56 + 32)
        if x + chip_w > width-pad:
            x, y = pad, y+chip_h+gap
        elements.append(f'<rect x="{x}" y="{y}" width="{chip_w}" height="{chip_h}" rx="{chip_h/2}" fill="#1C1B22" stroke="#39353F"/>')
        elements.append(f'<text x="{x+chip_w/2}" y="{y+chip_h/2}" dominant-baseline="central" text-anchor="middle" fill="#D7D2E0" font-size="{font}">{escape(label)}</text>')
        x += chip_w+gap
    return ''.join(elements), y+chip_h+pad

for mobile in [False, True]:
    canvas, width, font = (720, 688, 26) if mobile else (1200, 588, 22)
    cards = [card(title, labels, width, font) for title,labels in GROUPS]
    max_h = max(height for _,height in cards)
    height = sum(h for _,h in cards)+24 if mobile else max_h
    content = ''
    top = 0
    for i,(body,h) in enumerate(cards):
        x, y, box_h = (16, top, h) if mobile else (i*612, 0, max_h)
        content += f'<g transform="translate({x} {y})"><rect x="1" y="1" width="{width-2}" height="{box_h-2}" rx="20" fill="none" stroke="#35323D"/>{body}</g>'
        top += h+24
    desc = '. '.join(title+': '+', '.join(labels) for title, labels in GROUPS)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas}" height="{height}" viewBox="0 0 {canvas} {height}" role="img" aria-labelledby="title"><title id="title">{escape(desc)}</title><g font-family="Arial, Helvetica, sans-serif">{content}</g></svg>'
    ET.fromstring(svg)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/('design-skills-mobile.svg' if mobile else 'design-skills.svg')).write_text(svg)
