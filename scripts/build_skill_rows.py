"""Render colored, wrapping skill rows (requires Pillow for font metrics)."""
from pathlib import Path
from html import escape
from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'assets'/'v8'
OUT.mkdir(parents=True, exist_ok=True)
GROUPS = [
 ('Diseño UX/UI:', 'Sistemas de diseño | Diseño responsive | Wireframing | Prototipado interactivo | Diseño de interfaces | Diseño de componentes'),
 ('Diseño gráfico:', 'Identidad visual | Diseño de logotipos | Diseño de iconografía | Diseño de piezas digitales | Diseño para redes sociales | Diseño editorial | Composición visual | Tipografía | Diseño de presentaciones'),
]
for mobile in [False, True]:
 width, size, line, gap = (720, 32, 46, 28) if mobile else (1200, 22, 34, 24)
 regular = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf', size)
 bold = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', size)
 y = size
 body = ''
 for title, skills in GROUPS:
  body += f'<text x="0" y="{y}" font-size="{size}" font-weight="700" fill="#C4A0FF">{escape(title)}</text>'
  x = bold.getlength(title)+regular.getlength(' ')
  for word in skills.split(' '):
   length = regular.getlength(word)
   if x+length > width-4:
    x = 0
    y += line
   body += f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="#E6EDF3">{escape(word)}</text>'
   x += length+regular.getlength(' ')
  y += line+gap
 height = y-line-gap+12
 title = '. '.join(a+' '+b for a,b in GROUPS)
 svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><g font-family="Arial, Helvetica, sans-serif">{body}</g></svg>'
 (OUT/('skill-rows-mobile.svg' if mobile else 'skill-rows.svg')).write_text(svg)
