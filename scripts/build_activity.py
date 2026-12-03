"""Refresh public GitHub statistics and contribution charts. Standard library only."""
from datetime import datetime
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request,urlopen
import json
import os
import re

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'v2'
USER='soymaridev'

def fetch(url):
    headers={'User-Agent':'soymaridev-profile','Accept':'application/vnd.github+json' if 'api.github.com' in url else 'text/html'}
    token=os.environ.get('GITHUB_TOKEN')
    if token and url.startswith('https://api.github.com/'):
        headers['Authorization']='Bearer '+token
    with urlopen(Request(url,headers=headers),timeout=30) as response:
        return response.read().decode()

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if attrs.get('data-date') and 'data-level' in attrs:
            day=datetime.strptime(attrs['data-date'],'%Y-%m-%d').date()
            self.days.append((day,int(attrs['data-level'])))

def label(x,y,s,size=24,color='#B2AFBC',weight=400,extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(s))}</text>'

def generate(calendar_html,profile):
    parser=Calendar();parser.feed(calendar_html)
    days=sorted(parser.days)
    if len(days)<300:
        raise ValueError('Incomplete public contribution calendar; previous artwork is preserved.')
    match=re.search(r'id="js-contribution-activity-description"[^>]*>\s*([\d,]+)',calendar_html)
    if not match:
        raise ValueError('Contribution total unavailable; previous artwork is preserved.')
    total=int(match.group(1).replace(',',''))
    colors=['#29262E','#51435F','#78658B','#AB91C0','#D5C4E5']
    result={}
    for mobile in [False,True]:
        w,h=(720,540) if mobile else (1200,440)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">Actividad pública: {total} contribuciones en los últimos doce meses, {profile["public_repos"]} repositorios públicos y {profile["followers"]} seguidores.</title><rect width="{w}" height="{h}" rx="20" fill="#141416"/><g font-family="Arial, Helvetica, sans-serif">'
        stats=[(total,'contribuciones','en los últimos 12 meses'),(profile['public_repos'],'repositorios públicos','diseño y código'),(profile['followers'],'seguidores','en GitHub')]
        for i,(value,name,sub) in enumerate(stats):
            x,y=(34+i*228,58) if mobile else (48+i*384,65)
            svg+=label(x,y,value,48 if mobile else 54,'#D3C6E5',700)
            svg+=label(x,y+35,name,20 if mobile else 25,'#F1EFF6',600)
            if not mobile:svg+=label(x,y+65,sub,19)
        shown=days[-182:] if mobile else days
        first=shown[0][0]
        # Position real days in calendar weeks; empty cells never imply activity.
        sunday_offset=(first.weekday()+1)%7
        cell,gap=(19,6) if mobile else (15,5)
        startx,starty=(35,234) if mobile else (51,194)
        svg+=label(startx,starty-29,'Últimas 26 semanas' if mobile else 'Calendario de contribuciones · últimos 12 meses',22)
        for day,level in shown:
            index=(day-first).days+sunday_offset
            col,row=divmod(index,7)
            x,y=startx+col*(cell+gap),starty+row*(cell+gap)
            svg+=f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{colors[min(4,max(0,level))]}"><title>{day.isoformat()} · nivel {level} de contribuciones</title></rect>'
        legend_y=starty+7*(cell+gap)+27
        svg+=label(startx,legend_y,'Menos',18)
        for i,color in enumerate(colors):svg+=f'<rect x="{startx+66+i*23}" y="{legend_y-15}" width="16" height="16" rx="3" fill="{color}"/>'
        svg+=label(startx+190,legend_y,'Más',18)
        months=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']
        today=days[-1][0]
        updated=f'{today.day} {months[today.month-1]} {today.year}'
        footer_y=485 if mobile else 414
        svg+=label(startx,footer_y,'Datos públicos de GitHub · '+updated,20)
        if mobile:
            svg+=label(startx,footer_y+29,'Se actualiza cada día.',20)
        else:
            svg+=label(w-48,footer_y,'Actualización diaria',20,extra='text-anchor="end"')
        svg+='</g></svg>'
        result['activity-mobile.svg' if mobile else 'activity.svg']=svg
    return result

def main():
    calendar=fetch(f'https://github.com/users/{USER}/contributions')
    profile=json.loads(fetch(f'https://api.github.com/users/{USER}'))
    images=generate(calendar,profile)
    OUT.mkdir(parents=True,exist_ok=True)
    for name,svg in images.items():
        temporary=OUT/(name+'.tmp')
        temporary.write_text(svg)
        temporary.replace(OUT/name)
    print('Public activity updated:',', '.join(images))

if __name__=='__main__':main()
