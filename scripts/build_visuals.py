"""Generate editable profile artwork using only the Python standard library."""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'v7'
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

# Each state is real text. No masks, partial glyphs or independently moving cursor.
phrases=['interfaces intuitivas.','experiencias digitales.','identidades visuales.','productos con sentido.']
states=[]
def add_state(value,seconds):
    if states and states[-1][0]==value:
        states[-1]=(value,states[-1][1]+seconds)
    else:states.append((value,seconds))
add_state(phrases[0],2.4)
for index,current in enumerate(phrases):
    for length in range(len(current)-1,0,-1):add_state(current[:length],.055)
    add_state('',.45)
    following=phrases[(index+1)%len(phrases)]
    for length in range(1,len(following)+1):add_state(following[:length],.085)
    if index<len(phrases)-1:add_state(following,2.4)
duration=sum(seconds for value,seconds in states)
intervals={}
elapsed=0
for value,seconds in states:
    intervals.setdefault(value,[]).append((elapsed,elapsed+seconds))
    elapsed+=seconds

for mobile in [False,True]:
    w,h=(720,420) if mobile else (1200,300)
    base='''<defs><pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#797180" stroke-width=".8" opacity=".16" stroke-dasharray="3 7"/></pattern><radialGradient id="fade"><stop stop-color="white" stop-opacity=".9"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><mask id="grid-mask"><rect width="100%" height="100%" fill="url(#fade)"/></mask></defs>'''
    base+=f'<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#grid-mask)"/>'
    base+=text(w/2,58,'HOLA, SOY MARIA ANGELICA',20 if mobile else 18,'#C3B0D9',500,extra='text-anchor="middle" letter-spacing="3"')
    if mobile:
        y=188;size=40
        base+=text(w/2,130,'Yo diseño',46,WHITE,600,extra='text-anchor="middle" letter-spacing="-1"')
        lines=['Soy diseñadora UX/UI y visual,','con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual','y atención al detalle en cada proyecto.']
        for i,line in enumerate(lines):base+=text(w/2,254+i*36,line,25,MUTED,extra='text-anchor="middle"')
        def headline(value,cursor=True):
            caret='<tspan class="cursor" dx="3" fill="#D8D2E4" font-weight="300">|</tspan>' if cursor else ''
            # Center each complete prefix with its cursor, as in the portfolio.
            return f'<text x="{w/2}" y="{y}" font-size="{size}" fill="{WHITE}" text-anchor="middle">{escape(value)}{caret}</text>'
    else:
        y=133;size=44
        for i,line in enumerate(['Soy diseñadora UX/UI y visual, con conocimientos de desarrollo frontend.','Combino funcionalidad, sensibilidad visual y atención al detalle en cada proyecto.']):base+=text(w/2,197+i*34,line,23,MUTED,extra='text-anchor="middle"')
        def headline(value,cursor=True):
            caret='<tspan class="cursor" dx="3" fill="#D8D2E4" font-weight="300">|</tspan>' if cursor else ''
            # One text run owns prefix, changing phrase and caret; no position drift.
            return f'<text x="270" y="{y}" font-size="{size}" fill="{WHITE}"><tspan font-weight="600">Yo diseño </tspan><tspan>{escape(value)}</tspan>{caret}</text>'
    rules=[];animated=base
    for index,(value,windows) in enumerate(intervals.items()):
        points={0:0,100:0}
        for start,end in windows:
            points[100*start/duration]=1
            if end<duration-.000001:points[100*end/duration]=0
            elif start==0:points[100]=1
        # At the exact end of the final interval return to the initial full phrase.
        if value==phrases[0]:points[100]=1
        keyframes=''.join(f'{position:.8f}%{{opacity:{opacity}}}' for position,opacity in sorted(points.items()))
        rules.append(f'.f{index}{{animation:frame{index} {duration:.6f}s step-end infinite}}@keyframes frame{index}{{{keyframes}}}')
        animated+=f'<g class="frame f{index}" data-text="{escape(value,quote=True)}">{headline(value)}</g>'
    style='<style>.frame{opacity:0}.cursor{animation:blink 1.1s step-end infinite}@keyframes blink{50%{opacity:0}}'+''.join(rules)+'@media(prefers-reduced-motion:reduce){.frame,.cursor{animation:none}.frame{opacity:0}.f0{opacity:1}.cursor{opacity:0}}</style>'
    suffix='-mobile' if mobile else ''
    title='Hola, soy Maria Angelica. Yo diseño interfaces intuitivas, experiencias digitales, identidades visuales y productos con sentido. Diseñadora UX/UI y visual, con conocimientos de desarrollo frontend.'
    save('hero'+suffix+'.svg',w,h,style+animated,title)
    save('hero-static'+suffix+'.svg',w,h,base+headline(phrases[0],False),title)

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
            if slug in ['figma','ps','ai','ae','canva','react','nextdotjs','typescript','tailwindcss','javascript','threedotjs','github']:
                brand=ET.parse(ROOT/'assets'/'brand-logos'/(slug+'.svg')).getroot()
                if slug in ['threedotjs','github']:
                    # White monochrome marks stay legible on the dark GitHub canvas.
                    for node in brand.iter():
                        if node.tag.rsplit('}',1)[-1] in ['svg','g','path']:
                            node.set('fill',WHITE)
                # Preserve original fills and gradients; isolate IDs between logos.
                ids={node.attrib['id']:slug+'-'+node.attrib['id'] for node in brand.iter() if 'id' in node.attrib}
                for node in brand.iter():
                    for attr,value in list(node.attrib.items()):
                        if attr=='id':node.set(attr,ids[value]);continue
                        for old,new in ids.items():
                            value=value.replace('url(#'+old+')','url(#'+new+')')
                            if value=='#'+old:value='#'+new
                        node.set(attr,value)
                # Balance solid tiles against lighter, open marks at a compact size.
                icon_size={'figma':40,'ps':36,'ai':36,'ae':36,'canva':38,
                           'react':40,'nextdotjs':36,'typescript':34,'tailwindcss':40,
                           'javascript':34,'threedotjs':40,'github':36}[slug]
                brand.set('x',str(x-icon_size/2));brand.set('y',str(y+(64-icon_size)/2))
                brand.set('width',str(icon_size));brand.set('height',str(icon_size))
                ET.register_namespace('','http://www.w3.org/2000/svg')
                a+=ET.tostring(brand,encoding='unicode')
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

# The portfolio and Behance destinations are pending; README intentionally omits links.
for slug,label,color,w,mark in [('portfolio','PORTAFOLIO','#4B4E50',180,'◉'),('behance','BEHANCE','#285AD2',166,'Bē')]:
    art=rect(0,0,w,36,color,0)+text(12,24,mark,19,'#FFFFFF',700)+text(43,23,label,13,'#FFFFFF',700,extra='letter-spacing="1.6"')
    save('badge-'+slug+'.svg',w,36,art,label+' · enlace pendiente')
