from pathlib import Path
import json, html, math
ROOT=Path(__file__).resolve().parents[1]
def read(n): return json.loads((ROOT/'config'/n).read_text())
P,T,PROJECTS=read('profile.json'),read('theme.json'),read('projects.json')
def esc(s): return html.escape(str(s),quote=True)
def label(x,y,s,size=22,fill=None,weight=400):
    return f'<text x="{x}" y="{y}" font-family="system-ui, Segoe UI, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill or C["text"]}">{esc(s)}</text>'
def rect(x,y,w,h,fill,stroke='none',r=18): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{esc(title)}</title>{body}</svg>'
def save(name,w,h,body,title,folder='brand'):
    (ROOT/'assets'/folder/f'{name}-{MODE}.svg').write_text(svg(w,h,body,title))
def motion(s): return s if T.get('animation') else ''
for MODE in ('dark','light'):
    C=T[MODE]; a=C['accent']; s=C['second']; muted=C['muted']; line=C['line']
    defs=f'<defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{C["bg"]}"/><stop offset="1" stop-color="{C["panel"]}"/></linearGradient><pattern id="grid" width="42" height="42" patternUnits="userSpaceOnUse"><path d="M42 0H0V42" fill="none" stroke="{line}" stroke-opacity=".5"/></pattern></defs>'
    b=defs+rect(1,1,998,354,'url(#g)',line,28)+f'<rect x="650" y="2" width="348" height="352" rx="26" fill="url(#grid)" opacity=".7"/>'
    b+=f'<circle cx="820" cy="177" r="124" fill="none" stroke="{line}"/><circle cx="820" cy="177" r="94" fill="none" stroke="{a}" stroke-opacity=".45" stroke-dasharray="3 9"/><circle cx="820" cy="177" r="65" fill="{C["panel"]}" stroke="{s}" stroke-width="1.6"/>'
    b+=f'<g><ellipse cx="820" cy="177" rx="145" ry="48" transform="rotate(-34 820 177)" fill="none" stroke="{s}" stroke-opacity=".7"/><circle cx="940" cy="96" r="6" fill="{a}"/><circle cx="700" cy="258" r="4" fill="{s}"/>'+motion('<animateTransform attributeName="transform" type="rotate" from="0 820 177" to="360 820 177" dur="24s" repeatCount="indefinite"/>')+'</g>'
    for i in range(9):
        ang=i*math.tau/9; x=820+45*math.cos(ang); y=177+45*math.sin(ang)
        b+=f'<path d="M820 177 L{x:.1f} {y:.1f}" stroke="{line}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{a}"/>'
    b+=label(820,185,'SK',29,C['text'],700).replace('<text ','<text text-anchor="middle" ')
    b+=label(48,61,'SARTHAK / DEVELOPER PROFILE',17,a,700)+label(48,123,P['name'].split(' Srivastav')[0],49,C['text'],700)+label(48,179,'Srivastav',49,C['text'],700)+label(48,226,'AI / ML  ·  Full-stack  ·  Software engineering',22,s,600)+label(48,266,P['tagline'],20,muted)
    b+=f'<rect x="48" y="305" width="515" height="3" rx="1.5" fill="{line}"/><rect x="48" y="305" width="100" height="3" rx="1.5" fill="{a}">'+motion('<animate attributeName="x" values="48;463;48" dur="8s" repeatCount="indefinite"/>')+'</rect>'
    save('hero',1000,356,b,P['name']+' — AI and full-stack interests')
    b=rect(1,1,998,80,C['panel'],line,16)+label(30,48,'>',30,a,700)
    phrases=P['typing']
    if T.get('animation') and len(phrases)>1:
        n=len(phrases)
        for i,phrase in enumerate(phrases):
            values=';'.join('1' if j==i else '0' for j in range(n))+';'+('1' if i==0 else '0')
            times=';'.join(str(j/n) for j in range(n+1))
            b+=f'<g opacity="{1 if i==0 else 0}">'+label(68,48,phrase,26,C['text'],600)+f'<animate attributeName="opacity" values="{values}" keyTimes="{times}" calcMode="discrete" dur="{n*4}s" repeatCount="indefinite"/></g>'
    else: b+=label(68,48,phrases[0],26,C['text'],600)
    # static readable default + animated cursor
    b+=f'<rect x="630" y="26" width="3" height="30" fill="{a}">'+motion('<animate attributeName="opacity" values="1;1;0;0;1" dur="2s" repeatCount="indefinite"/>')+'</rect>'
    save('terminal',1000,82,b,phrases[0])
    b=rect(1,1,998,128,C['bg'],line,20)+label(35,52,'Always learning. Always building.',31,C['text'],700)+label(35,89,'Always evolving.',25,a,600)+f'<path d="M700 100 Q760 20 820 100 T940 100" fill="none" stroke="{s}" stroke-width="2" stroke-dasharray="8 8">'+motion('<animate attributeName="stroke-dashoffset" from="0" to="32" dur="4s" repeatCount="indefinite"/>')+'</path>'
    save('footer',1000,130,b,'Always learning. Always building. Always evolving.')
    b=rect(1,1,998,280,C['bg'],line,22)
    for i,(category,skills) in enumerate(P['skills'].items()):
        x=22+(i%3)*325; y=20+(i//3)*127
        b+=rect(x,y,306,112,C['panel'],line,14)+label(x+16,y+31,category,20,a,700)
        # show first three compact examples, full list remains native text
        b+=label(x+16,y+62,skills[0],18,C['text'],600)
        if len(skills)>1: b+=label(x+16,y+88,skills[1],17,muted)
        b+=f'<circle cx="{x+285}" cy="{y+24}" r="4" fill="{s}">'+motion(f'<animate attributeName="opacity" values="1;.35;1" dur="{3+i/2}s" repeatCount="indefinite"/>')+'</circle>'
    save('stack',1000,282,b,'Core technology categories')
    for i,p in enumerate(PROJECTS):
        b=rect(1,1,998,205,C['bg'],line,24)+rect(28,28,150,150,C['panel'],line,22)
        b+=f'<circle cx="103" cy="103" r="49" fill="none" stroke="{a}" stroke-width="3"/><path d="M78 101 L97 120 L130 83" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="144" cy="75" r="5" fill="{s}">'+motion('<animate attributeName="opacity" values="1;.3;1" dur="4s" repeatCount="indefinite"/>')+'</circle>'
        b+=label(210,54,p.get('status','Selected project').upper(),16,a,700)+label(210,104,p['name'],42,C['text'],700)+label(210,145,p.get('stack','Software project')[:65],20,muted)+label(210,176,'View project on GitHub →' if p.get('repo') else 'Personal product initiative',19,s,600)
        save(f'project-{i+1}',1000,207,b,p['name'])
