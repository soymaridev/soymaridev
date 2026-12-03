"""Generate editable SVG artwork. Pillow measures the hero's writing reveal."""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'v3'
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
        # No panel behind this content: the GitHub background stays visible.
        a+=rect(x+26,y+26,64,64,'none',16)
        a+=f'<g transform="translate({x+40} {y+38})" stroke="{PURPLE}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round">{icons[icon]}</g>'
        a+=text(x+(114 if mobile else 26),y+(65 if mobile else 134),title,32 if mobile else 28,WHITE,700)
        for j,line in enumerate(lines):a+=text(x+(114 if mobile else 26),y+(111 if mobile else 173)+j*(33 if mobile else 27),line,26 if mobile else 22,MUTED)
    save('focus-mobile.svg' if mobile else 'focus.svg',w,h,a,'Mi enfoque: diseño UX/UI centrado en las personas; desarrollo frontend del prototipo al navegador; visión de producto que conecta diseño y función.')

# A real write/hold/delete loop, with a static equivalent and reduced motion.
from PIL import ImageFont
phrases=['interfaces intuitivas.','experiencias digitales.','identidades visuales.','productos con sentido.']
segments=[]
elapsed=0
for phrase in phrases:
    writing=len(phrase)*.075
    deleting=len(phrase)*.03
    segment=(elapsed,elapsed+writing,elapsed+writing+2.4,elapsed+writing+2.4+deleting,elapsed+writing+2.4+deleting+.45)
    segments.append(segment)
    elapsed=segment[-1]
duration=elapsed
for mobile in [False,True]:
    w,h=(720,490) if mobile else (1200,340)
    base=''
    base+='''<defs><pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#797180" stroke-width=".8" opacity=".16" stroke-dasharray="3 7"/></pattern><radialGradient id="fade"><stop stop-color="white" stop-opacity=".9"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><mask id="grid-mask"><rect width="100%" height="100%" fill="url(#fade)"/></mask></defs>'''
    base+=f'<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#grid-mask)"/>'
    base+=text(w/2,66,'HOLA, SOY MARIA ANGELICA',22 if mobile else 19,'#C3B0D9',500,extra='text-anchor="middle" letter-spacing="3"')
    size=47 if mobile else 56
    font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',size)
    widths=[font.getlength(p) for p in phrases]
    if mobile:
        base+=text(w/2,153,'Yo diseño',57,WHITE,600,extra='text-anchor="middle" letter-spacing="-2"')
        y=222;x=(w-max(widths))/2
        lines=['Soy diseñadora UX/UI y visual,','con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual','y atención al detalle en cada proyecto.']
        for i,line in enumerate(lines):base+=text(w/2,300+i*39,line,27,MUTED,extra='text-anchor="middle"')
    else:
        y=153
        bold=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',size)
        prefix=bold.getlength('Yo diseño ')
        start=(w-prefix-max(widths))/2
        base+=text(start,y,'Yo diseño',size,WHITE,600,extra='letter-spacing="-1"')
        x=start+prefix-4
        for i,line in enumerate(['Soy diseñadora UX/UI y visual, con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual y atención al detalle en cada proyecto.']):base+=text(w/2,229+i*39,line,25,MUTED,extra='text-anchor="middle"')
    animated=base
    rules=[]
    pct=lambda n:round(100*n/duration,5)
    for i,(phrase,segment,width) in enumerate(zip(phrases,segments,widths)):
        start,typed,held,deleted,end=map(pct,segment)
        reveal=f'reveal-{i}'
        animated+=f'<defs><clipPath id="{reveal}"><rect class="mask-{i}" x="{x}" y="{y-size-4}" width="{width+4}" height="{size+20}"/></clipPath></defs>'
        animated+=f'<g class="phrase p{i}"><g clip-path="url(#{reveal})">{text(x,y,phrase,size,WHITE)}</g><g class="move-{i}"><rect class="cursor" x="{x}" y="{y-size+6}" width="2" height="{size}" fill="#D8D2E4"/></g></g>'
        show=(f'0%,{end-.001}%{{opacity:1}}{end}%,100%{{opacity:0}}' if i==0 else f'0%,{start-.001}%{{opacity:0}}{start}%,{end-.001}%{{opacity:1}}{end}%,100%{{opacity:0}}')
        clip=f'0%,{start}%{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({len(phrase)},end)}}{typed}%,{held}%{{clip-path:inset(0 0 0 0);animation-timing-function:steps({len(phrase)},end)}}{deleted}%,100%{{clip-path:inset(0 100% 0 0)}}'
        move=f'0%,{start}%{{transform:translateX(0);animation-timing-function:steps({len(phrase)},end)}}{typed}%,{held}%{{transform:translateX({width}px);animation-timing-function:steps({len(phrase)},end)}}{deleted}%,100%{{transform:translateX(0)}}'
        rules.append(f'.p{i}{{animation:show-{i} {duration}s step-end infinite}}.mask-{i}{{animation:clip-{i} {duration}s linear infinite}}.move-{i}{{animation:move-{i} {duration}s linear infinite}}@keyframes show-{i}{{{show}}}@keyframes clip-{i}{{{clip}}}@keyframes move-{i}{{{move}}}')
    style='<style>.phrase{opacity:0}.cursor{animation:blink 1.1s step-end infinite}@keyframes blink{50%{opacity:0}}'+''.join(rules)+'@media(prefers-reduced-motion:reduce){.phrase,.cursor,[class^="move-"],[class^="mask-"]{animation:none}.phrase{opacity:0}.p0{opacity:1}.cursor{opacity:0}[class^="mask-"]{clip-path:none}}</style>'
    suffix='-mobile' if mobile else ''
    title='Hola, soy Maria Angelica. Yo diseño interfaces intuitivas, experiencias digitales, identidades visuales y productos con sentido. Diseñadora UX/UI y visual, con conocimientos de desarrollo frontend.'
    save('hero'+suffix+'.svg',w,h,style+animated,title)
    static=base+text(x,y,phrases[0],size,WHITE)
    save('hero-static'+suffix+'.svg',w,h,static,title)

# Design tools are taken from the user's portfolio, rather than guessed.
design_tools=[('figma','Figma','#F5A5FF'),('ps','Photoshop','#65B8FF'),('ai','Illustrator','#FFB36E'),('ae','After Effects','#C5A6FF'),('canva','Canva','#53D6D0')]
dev_tools=[tools[i] for i in [0,1,2,3,4,5,7]]
for mobile in [False,True]:
    w,h=(720,670) if mobile else (1200,350)
    a=''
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
            a+=rect(x-32,y,64,64,'none',15)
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
save('footer.svg',1200,112,text(36,51,'Diseño que se entiende y se siente.',29,WHITE,500)+text(36,86,'Maria Angelica · Diseño UX/UI & visual · Frontend',21,MUTED),'Maria Angelica. Diseño UX/UI y visual, con conocimientos de frontend.')
save('footer-mobile.svg',720,140,text(30,57,'Diseño que se entiende y se siente.',30,WHITE,500)+text(30,102,'Maria Angelica · UX/UI & visual · Frontend',23,MUTED),'Maria Angelica. Diseño UX/UI y visual, con conocimientos de frontend.')

# Compact, rectangular links inspired by the supplied badge reference.
for slug,label,color,w,icon in [('projects','PROYECTOS','#4B4E50',178,'github'),('linkedin','LINKEDIN','#087AB9',164,'linkedin'),('email','EMAIL','#C74A42',140,'mail'),('pause','PAUSAR','#57515F',134,'pause'),('play','ANIMAR','#57515F',134,'play')]:
    art=rect(0,0,w,36,color,0)
    if icon=='github':
        paths=''.join('<path d="'+e.attrib['d']+'" fill="white"/>' for e in ET.parse(ROOT/'assets/icons/github.svg').iter() if 'd' in e.attrib)
        art+='<g transform="translate(12 9) scale(.75)">'+paths+'</g>'
    elif icon=='linkedin':
        art+=text(15,25,'in',21,'#FFFFFF',700)
    elif icon=='mail':
        art+='<path d="M13 12h18v13H13zm0 0 9 7 9-7" fill="none" stroke="white" stroke-width="1.8" stroke-linejoin="round"/>'
    elif icon=='pause':
        art+='<path d="M17 10v16M26 10v16" stroke="white" stroke-width="4"/>'
    else:
        art+='<path d="M17 9v18l14-9Z" fill="white"/>'
    art+=text(42,23,label,13,'#FFFFFF',700,extra='letter-spacing="1.7"')
    save('badge-'+slug+'.svg',w,36,art,label)
