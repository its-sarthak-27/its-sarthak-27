"""Render local theme-aware statistics and project metadata from a real snapshot."""
from pathlib import Path
import json, html
R=Path(__file__).resolve().parents[1]
data=json.loads((R/'assets/generated/public-data.json').read_text()); themes=json.loads((R/'config/theme.json').read_text()); projects=json.loads((R/'config/projects.json').read_text())
def e(s): return html.escape(str(s))
for mode,c in themes.items():
 if mode not in ('dark','light'): continue
 def txt(x,y,v,size=20,color='text',weight=400): return f'<text x="{x}" y="{y}" font-family="system-ui,sans-serif" font-size="{size}" font-weight="{weight}" fill="{c[color]}">{e(v)}</text>'
 def box(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{c["panel"]}" stroke="{c["line"]}"/>'
 def write(n,w,h,b,title): (R/'assets/generated'/f'{n}-{mode}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{e(title)}</title>{b}</svg>')
 b=box(1,1,998,320)+txt(30,39,'PUBLIC REPOSITORY SNAPSHOT',16,'accent',700)
 for i,(name,value) in enumerate([('Original repositories',data['repositories']),('Stars received',data['stars']),('Forks received',data['forks'])]):
  x=30+i*316;b+=box(x,59,300,104)+txt(x+20,100,name,17,'muted')+txt(x+20,143,value,36,'text',700)
 b+=txt(30,200,'Primary languages by repository count',19,'text',600)
 langs=sorted(data['languages'].items(),key=lambda x:(-x[1],x[0]))[:5]; total=sum(v for _,v in langs) or 1; x=30
 for i,(language,count) in enumerate(langs):
  w=940*count/total; b+=f'<rect x="{x}" y="221" width="{w}" height="15" rx="5" fill="{c["accent"] if i%2==0 else c["second"]}" opacity="{1-i*.12}"/>';x+=w
 b+=txt(30,267,'  ·  '.join(f'{k} {v}' for k,v in langs) or 'No classified repositories',18,'muted')+txt(30,302,'Updated '+data['updated']+' UTC · public, non-fork repositories only',15,'muted')
 write('metrics',1000,322,b,'Public GitHub repository statistics')
 for i,p in enumerate(projects):
  d=data['projects'].get(p.get('repo',''))
  if d: write(f'project-meta-{i+1}',1000,48,txt(16,30,f'{d["stars"]} stars  ·  {d["forks"]} forks  ·  updated {data["updated"]}',19,'muted'),p['name']+' public metrics')
