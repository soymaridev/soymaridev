"""Generate editable SVG artwork. Pillow measures the hero's writing reveal."""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'v2'
OUT.mkdir(parents=True,exist_ok=True)
BG='#141416'; WHITE='#F1EFF6'; MUTED='#B2AFBC'; PURPLE='#C1ADDC'

def text(x,y,s,size=26,color=WHITE,weight=400,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(s)}</text>'

def rect(x,y,w,h,fill,rx=16,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

def save(name,w,h,content,title):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs><radialGradient id="glow" cx="90%" cy="0%" r="85%"><stop stop-color="#342052" stop-opacity=".8"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient><linearGradient id="name"><stop stop-color="#D8BCFF"/><stop offset="1" stop-color="#A56AF2"/></linearGradient></defs><g font-family="Arial, Helvetica, sans-serif">{content}</g></svg>'''
    ET.fromstring(svg)
    (OUT/name).write_text(svg)

tools=[('react','React','#61DAFB'),('nextdotjs','Next.js',WHITE),('typescript','TypeScript','#78ADFF'),('tailwindcss','Tailwind CSS','#38BDF8'),('javascript','JavaScript','#F7DF1E'),('threedotjs','Three.js',WHITE),('gsap','GSAP','#A8EA60'),('github','GitHub',WHITE)]
focus=[('Diseño UX/UI',['Entender a las personas.','Ordenar la información.','Dar forma a interfaces claras.'],'layout'),('Frontend',['Del prototipo al navegador.','Interfaces adaptables.','Interacciones bien resueltas.'],'code'),('Visión de producto',['Conectar diseño y función.','Pensar en el recorrido completo.','Refinar los detalles.'],'layers')]
icons={'layout':'<rect x="4" y="5" width="28" height="26" rx="3"/><path d="M4 13h28M14 13v18"/>','code':'<path d="m12 9-9 9 9 9m12-18 9 9-9 9M21 5l-6 26"/>','layers':'<path d="m18 3 15 9-15 9L3 12zm-15 18 15 9 15-9M3 29l15 9 15-9"/>'}
for mobile in [False,True]:
    w,h=(720,654) if mobile else (1200,242)
    a=''
    for i,(title,lines,icon) in enumerate(focus):
        x,y,cw,ch=(0,i*218,720,202) if mobile else (i*406,0,388,242)
        a+=rect(x+1,y+1,cw-2,ch-2,'#1D1C21',20,'#37343E')
        a+=rect(x+26,y+26,64,64,'#302C38',16)
        a+=f'<g transform="translate({x+40} {y+38})" stroke="{PURPLE}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round">{icons[icon]}</g>'
        a+=text(x+(114 if mobile else 26),y+(65 if mobile else 134),title,32 if mobile else 28,WHITE,700)
        for j,line in enumerate(lines):a+=text(x+(114 if mobile else 26),y+(111 if mobile else 173)+j*(33 if mobile else 27),line,26 if mobile else 22,MUTED)
    save('focus-mobile.svg' if mobile else 'focus.svg',w,h,a,'Mi enfoque: diseño UX/UI centrado en las personas; desarrollo frontend del prototipo al navegador; visión de producto que conecta diseño y función.')

# Hero adapted from the portfolio reference; that source folder stays read-only.
# The short writing reveal plays once and settles; it never tracks the cursor.
for mobile in [False,True]:
    from PIL import ImageFont
    w,h=(720,490) if mobile else (1200,340)
    a=rect(0,0,w,h,'#141416',20)
    a+='''<defs><pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#797180" stroke-width=".8" opacity=".16" stroke-dasharray="3 7"/></pattern><radialGradient id="fade"><stop stop-color="white" stop-opacity=".9"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><mask id="grid-mask"><rect width="100%" height="100%" fill="url(#fade)"/></mask></defs>'''
    a+=f'<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#grid-mask)"/>'
    a+=text(w/2,66,'HOLA, SOY MARIA ANGELICA',22 if mobile else 19,'#C3B0D9',500,extra='text-anchor="middle" letter-spacing="3"')
    if mobile:
        a+=text(w/2,153,'Yo diseño',57,WHITE,600,extra='text-anchor="middle" letter-spacing="-2"')
        size=47; y=222; x=62
        lines=['Soy diseñadora UX/UI y visual,','con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual','y atención al detalle en cada proyecto.']
        for i,line in enumerate(lines):a+=text(w/2,300+i*39,line,27,MUTED,extra='text-anchor="middle"')
    else:
        size=56;y=153
        bold=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',size)
        regular=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',size)
        prefix=bold.getlength('Yo diseño ')
        width=regular.getlength('interfaces intuitivas.')
        start=(w-prefix-width)/2
        a+=text(start,y,'Yo diseño',size,WHITE,600,extra='letter-spacing="-1"')
        x=start+prefix-4
        for i,line in enumerate(['Soy diseñadora UX/UI y visual, con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual y atención al detalle en cada proyecto.']):
            a+=text(w/2,229+i*39,line,25,MUTED,extra='text-anchor="middle"')
    font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',size)
    tw=round(font.getlength('interfaces intuitivas.'))
    if mobile:x=(w-tw)/2
    a+=f'<defs><clipPath id="typing-clip"><rect class="typing-mask" x="{x}" y="{y-size-4}" width="{tw+4}" height="{size+20}"/></clipPath></defs>'
    a+=f'<g clip-path="url(#typing-clip)">{text(x,y,"interfaces intuitivas.",size,WHITE,400)}</g>'
    a+=f'<rect class="typing-cursor" x="{x}" y="{y-size+6}" width="2" height="{size}" fill="#D8D2E4"/>'
    static=a
    style=f'''<style>.typing-mask{{clip-path:inset(0 100% 0 0);animation:write 1.5s steps(21,end) .3s both}}.typing-cursor{{animation:cursor-move 1.5s steps(21,end) .3s forwards,cursor-hide 4.2s step-end .3s forwards}}@keyframes write{{to{{clip-path:inset(0 0 0 0)}}}}@keyframes cursor-move{{to{{transform:translateX({tw}px)}}}}@keyframes cursor-hide{{0%,20%,40%,60%,80%{{opacity:1}}10%,30%,50%,70%,90%,100%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.typing-mask{{animation:none;clip-path:none}}.typing-cursor{{animation:none;opacity:0}}}}</style>'''
    suffix='-mobile' if mobile else ''
    title='Hola, soy Maria Angelica. Yo diseño interfaces intuitivas. Soy diseñadora UX/UI y visual, con conocimientos de desarrollo frontend. Combino funcionalidad, sensibilidad visual y atención al detalle en cada proyecto.'
    save('hero'+suffix+'.svg',w,h,style+a,title)
    save('hero-static'+suffix+'.svg',w,h,static.replace('class="typing-cursor"','opacity="0"'),title)

# Design tools are taken from the user's portfolio, rather than guessed.
design_tools=[('figma','Figma','#F5A5FF'),('ps','Photoshop','#65B8FF'),('ai','Illustrator','#FFB36E'),('ae','After Effects','#C5A6FF'),('canva','Canva','#53D6D0')]
dev_tools=[tools[i] for i in [0,1,2,3,4,5,7]]
for mobile in [False,True]:
    w,h=(720,670) if mobile else (1200,350)
    a=rect(0,0,w,h,BG,20)
    for group_index,(heading,items) in enumerate([('Diseño',design_tools),('Frontend',dev_tools)]):
        if mobile:
            cols=3 if group_index==0 else 4
            top=0 if group_index==0 else 334
            a+=text(26,top+36,heading,25,WHITE,600)
            cell=(w-32)/cols
            offset=16
            base=top+60
        else:
            cols=len(items);cell=960/cols;offset=198;base=22+group_index*166
            a+=text(28,base+46,heading,25,WHITE,600)
        for i,(slug,label,color) in enumerate(items):
            x=offset+(i%cols)*cell+cell/2
            y=base+(i//cols)*136
            a+=rect(x-32,y,64,64,'#242329',15,'#45414E')
            if slug in ['ps','ai','ae','canva']:
                a+=text(x,y+43,{'ps':'Ps','ai':'Ai','ae':'Ae','canva':'C'}[slug],31,color,600,extra='text-anchor="middle"')
            else:
                source=ET.parse(ROOT/'assets'/'icons'/(slug+'.svg'))
                paths=''.join(f'<path d="{e.attrib["d"]}" fill="{color}"/>' for e in source.iter() if 'd' in e.attrib)
                a+=f'<g transform="translate({x-18} {y+14}) scale(1.5)">{paths}</g>'
            a+=text(x,y+101,label,23 if mobile else 20,MUTED,extra='text-anchor="middle"')
    save('skills-mobile.svg' if mobile else 'skills.svg',w,h,a,'Diseño: Figma, Photoshop, Illustrator, After Effects y Canva. Frontend: React, Next.js, TypeScript, Tailwind CSS, JavaScript, Three.js y GitHub.')

save('button-contact.svg',250,56,rect(1,1,248,54,'#242127',27,'#514858')+text(125,35,'Hablemos de tu proyecto',18,WHITE,500,extra='text-anchor="middle"'),'Hablemos de tu proyecto')

# Portfolio buttons and closing signature.
save('button-projects.svg',240,56,rect(1,1,238,54,'#EEEBF4',27,'#EEEBF4')+text(120,35,'Ver proyectos',21,'#232029',500,extra='text-anchor="middle"'),'Ver proyectos destacados')
save('footer.svg',1200,112,rect(0,0,1200,112,BG,16)+text(36,51,'Diseño que se entiende y se siente.',29,WHITE,500)+text(36,86,'Maria Angelica · Diseño UX/UI & visual · Frontend',21,MUTED),'Maria Angelica. Diseño UX/UI y visual, con conocimientos de frontend.')
save('footer-mobile.svg',720,140,rect(0,0,720,140,BG,16)+text(30,57,'Diseño que se entiende y se siente.',30,WHITE,500)+text(30,102,'Maria Angelica · UX/UI & visual · Frontend',23,MUTED),'Maria Angelica. Diseño UX/UI y visual, con conocimientos de frontend.')
