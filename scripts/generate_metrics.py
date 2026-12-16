"""Generate theme-aware animated statistics from a real public repository snapshot."""
from pathlib import Path
import json,html
R=Path(__file__).resolve().parents[1]
d=json.loads((R/'assets/generated/public-data.json').read_text()); projects=json.loads((R/'config/projects.json').read_text()); theme=json.loads((R/'config/theme.json').read_text()); icons=json.loads((R/'assets/icons/lucide.json').read_text())
colors=['#7355DF','#E47439','#0C9F9D','#BA3F94','#357FC9','#8A6ED0']
for mode in ('dark','light'):
 dark=mode=='dark';bg='#131732' if dark else '#F2F1FF';panel='#22264B' if dark else '#FFFFFF';ink='#F6F6FF' if dark else '#202451';muted='#AEB8D9' if dark else '#526183';line='#404768' if dark else '#D8D7F1'
 def txt(x,y,s,size=20,color=ink,weight=500):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(str(s))}</text>'
 def rec(x,y,w,h,c,r=16,stroke='none'):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}"/>'
 def ico(n,x,y,sz,col='#fff'):
  nodes=icons.get(n,icons['CodeXml']);body=''.join('<'+t+' '+' '.join(f'{k}="{html.escape(str(v),quote=True)}"' for k,v in a.items())+'/>' for t,a in nodes)
  return f'<g transform="translate({x} {y}) scale({sz/24})" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
 def motion(s):return s if theme.get('animation',True) else ''
 def write(n,w,h,b,title):
  (R/'assets/generated'/f'{n}-{mode}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{html.escape(title)}</title>{b}</svg>')
 b=rec(1,1,998,345,bg,24,line)+ico('ChartNoAxesCombined',25,24,28,colors[0])+txt(65,47,'PUBLIC REPOSITORY SNAPSHOT',22,ink,700)
 for i,(n,v,ic) in enumerate([('Repositories',d['repositories'],'Boxes'),('Stars received',d['stars'],'Star'),('Forks received',d['forks'],'GitFork')]):
  x=20+326*i;col=colors[i];b+=rec(x,68,308,123,panel,18,col)+rec(x+15,84,49,49,col,13)+ico(ic,x+27,96,25)+txt(x+78,106,n,20,muted,600)+txt(x+78,152,v,39,ink,700)
  b+=f'<rect x="{x+2}" y="70" width="304" height="119" rx="17" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="22 820">{motion("<animate attributeName=\"stroke-dashoffset\" from=\"0\" to=\"-842\" dur=\"9s\" repeatCount=\"indefinite\"/>")}</rect>'
 b+=txt(24,226,'Primary languages by repository count',20,ink,700)
 langs=sorted(d['languages'].items(),key=lambda x:(-x[1],x[0]))[:5];total=sum(v for _,v in langs) or 1;x=24
 for i,(k,v) in enumerate(langs):
  w=952*v/total;b+=rec(x,244,w,15,colors[i],6);x+=w
 b+=txt(24,289,'  ·  '.join(f'{k} {v}' for k,v in langs) or 'No classified repositories',18,muted)
 b+=txt(24,325,'Updated '+d['updated']+' UTC · public, non-fork repositories only',16,muted)
 write('metrics',1000,347,b,'Public GitHub repository statistics')
 for i,p in enumerate(projects,1):
  m=d['projects'].get(p.get('repo',''))
  if m:
   b=rec(1,1,998,60,bg,14,line)+ico('Star',20,17,25,colors[1])+txt(54,38,f'{m["stars"]} stars',19,ink,700)+ico('GitFork',220,17,25,colors[0])+txt(252,38,f'{m["forks"]} forks',19,ink,700)+txt(450,38,'Updated '+d['updated'],17,muted)+f'<circle cx="964" cy="30" r="7" fill="{colors[2]}">{motion("<animate attributeName=\"opacity\" values=\".3;1;.3\" dur=\"3s\" repeatCount=\"indefinite\"/>")}</circle>'
   write(f'project-meta-{i}',1000,62,b,p['name']+' public metrics')
