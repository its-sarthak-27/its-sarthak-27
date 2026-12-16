"""Build the colorful Galaxy profile theme. Self-contained SVG art, no remote image loading."""
from pathlib import Path
import json, html, math, base64
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[1]
P=json.loads((R/'config/profile.json').read_text()); PROJECTS=json.loads((R/'config/projects.json').read_text())
T=json.loads((R/'config/theme.json').read_text()); L=json.loads((R/'assets/icons/lucide.json').read_text())
D=R/'assets/brand'; D.mkdir(exist_ok=True)
def esc(s): return html.escape(str(s),quote=True)
def rect(x,y,w,h,c,rad=18,stroke='none',extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}" stroke="{stroke}" {extra}/>'
def text(x,y,s,size=22,color=None,weight=500,anchor='start'):return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color or C["text"]}" text-anchor="{anchor}">{esc(s)}</text>'
def icon(n,x,y,size,color,brand=False):
 path=R/'assets/icons'/f'{n}.svg'
 if brand and path.exists():
  root=ET.parse(path).getroot(); body=''.join(f'<path d="{esc(el.attrib["d"])}"/>' for el in root.iter() if el.tag.endswith('path') and 'd' in el.attrib)
  return f'<g transform="translate({x} {y}) scale({size/24})" fill="{color}">{body}</g>'
 body=''.join(f'<{tag} '+ ' '.join(f'{k}="{esc(v)}"' for k,v in attrs.items())+'/>' for tag,attrs in L.get(n,L['CodeXml']))
 return f'<g transform="translate({x} {y}) scale({size/24})" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
def anim(a):return a if T.get('animation',True) else ''
def grad(id,a,b):return f'<linearGradient id="{id}" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def tile(x,y,w,h,a,b,r=20):
 return rect(x,y,w,h,C['panel'],r,C['line'])+rect(x,y,w,h,'none',r,a,'stroke-width="1.7" stroke-opacity=".75"')+f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="{r-2}" fill="none" stroke="{b}" stroke-width="2.5" stroke-dasharray="32 {2*(w+h)-32}" stroke-linecap="round" opacity=".85">{anim(f"<animate attributeName=\"stroke-dashoffset\" from=\"0\" to=\"{-2*(w+h)}\" dur=\"11s\" repeatCount=\"indefinite\"/>")}</rect>'
def orb(cx,cy,r,color):
 return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity=".12"/><circle cx="{cx}" cy="{cy}" r="{r/3}" fill="{color}">{anim("<animate attributeName=\"opacity\" values=\".5;1;.5\" dur=\"4s\" repeatCount=\"indefinite\"/>")}</circle>'
def frame(w,h,body,a,b,title):
 defs=f'<defs>{grad("background",C["bg"],C["surface"])}{grad("accent",a,b)}{grad("heroInk",C["hero1"],C["hero2"])}<pattern id="dots" width="23" height="23" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{C["line"]}" opacity=".65"/></pattern><radialGradient id="glow"><stop stop-color="{a}" stop-opacity=".24"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient></defs>'
 bg=rect(1,1,w-2,h-2,'url(#background)',28,C['line'])+rect(3,3,w-6,h-6,'url(#dots)',27)+f'<ellipse cx="{w*.86}" cy="{h*.16}" rx="{w*.46}" ry="{h*.75}" fill="url(#glow)"/>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{esc(title)}</title>{defs}{bg}{body}</svg>'
def save(n,w,h,body,a,b,title): (D/f'{n}-{mode}.svg').write_text(frame(w,h,body,a,b,title))
def pill(x,y,w,label,i,a,brand=False):
 return rect(x,y,w,42,C['panel'],13,C['line'])+rect(x+7,y+7,28,28,a,8)+f'<rect x="{x+7}" y="{y+7}" width="28" height="28" rx="8" fill="none" stroke="{a}" stroke-width="3" opacity=".7">{anim(chr(60)+chr(97)+chr(110)+chr(105)+chr(109)+chr(97)+chr(116)+chr(101)+' attributeName="opacity" values=".7;.15;.7" dur="3.8s" repeatCount="indefinite"/'+chr(62))}</rect>'+icon(i,x+13,y+13,16,'#ffffff',brand)+text(x+44,y+27,label,17,C['text'],600)
def circle_icon(x,y,r,n,a,b,brand=False):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["panel"]}" stroke="{a}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r-6}" fill="{a}" opacity=".16"/>'+icon(n,x-r*.47,y-r*.47,r*.94,C['iconInk'] if brand else b,brand)
def badge(x,y,w,label,n,a):return rect(x,y,w,42,a,13)+icon(n,x+12,y+10,22,'#fff')+text(x+42,y+27,label,17,'#fff',700)
def dotline(x1,y1,x2,y2,a):
 return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{a}" stroke-width="2" stroke-opacity=".7" stroke-dasharray="5 6">{anim("<animate attributeName=\"stroke-dashoffset\" from=\"0\" to=\"44\" dur=\"5s\" repeatCount=\"indefinite\"/>")}</path>'
pairs=[('#7755F6','#EB43AD'),('#0078C4','#12B8C4'),('#0B9B77','#B2C744'),('#EE6B27','#EC4199'),('#A043DD','#617BFC'),('#E66165','#ECAA32')]
tech=[
 ('Languages','CodeXml',[('Python','python','#3776AB'),('C++','cplusplus','#0866A6'),('JavaScript','javascript','#9C7800'),('SQL','Database','#D96D26')]),
 ('Frontend','Monitor',[('React.js','react','#087EA4'),('HTML5','html5','#E44D26'),('CSS3','css','#663399')]),
 ('Backend','Server',[('Node.js','nodedotjs','#43853D'),('Express.js','express','#576078')]),
 ('AI & ML','BrainCircuit',[('Machine Learning','BrainCircuit','#7850DF'),('Deep Learning','Network','#B236C9'),('NLP','BookOpen','#0079B0'),('Generative AI','Sparkles','#DB3884')]),
 ('Data & databases','Database',[('Pandas','pandas','#6553AA'),('NumPy','numpy','#3A79B7'),('PostgreSQL','postgresql','#336791'),('MongoDB','mongodb','#158842')]),
 ('Engineering','Workflow',[('Data Structures','Layers','#DE7841'),('Git & GitHub','git','#E94E31'),('Cloud Deployment','Cloud','#2276E8'),('AI-assisted Coding','CodeXml','#8B42D4')])
]
for mode in ['dark','light']:
 C={'bg':'#0B0D24','surface':'#20234D','panel':'#171C39','text':'#F5F5FF','muted':'#AFB9DE','line':'#394167','hero1':'#99CBFF','hero2':'#F194E3','iconInk':'#DDE9FF'} if mode=='dark' else {'bg':'#F4F0FF','surface':'#E6F7FF','panel':'#FFFFFF','text':'#1C2450','muted':'#525E82','line':'#D3D2EC','hero1':'#3D39C8','hero2':'#B32183','iconInk':'#323B6A'}
 # Hero: kinetic orbital hub with real icons
 a,b=pairs[0]; body=text(42,53,'DEVELOPER PORTFOLIO',19,C['muted'],700)
 body+=text(42,129,'Sarthak Kumar',61,'url(#heroInk)',700)+text(42,196,'Srivastav',61,C['text'],700)+text(46,240,'AI / ML  •  SOFTWARE  •  FULL STACK',23,C['muted'],700)
 body+=text(46,286,'Building intelligent software',27,C['text'],500)+text(46,321,'for real-world problems.',27,C['text'],500)
 body+=badge(43,366,174,'AI / ML','BrainCircuit','#7748DF')+badge(229,366,175,'Full stack','CodeXml','#0C86B2')+badge(416,366,154,'Builder','Rocket','#C62D83')
 body+=f'<circle cx="782" cy="225" r="142" fill="url(#glow)" stroke="{C["line"]}"/><circle cx="782" cy="225" r="107" fill="none" stroke="{a}" stroke-width="2" stroke-dasharray="5 9">{anim("<animateTransform attributeName=\"transform\" type=\"rotate\" from=\"0 782 225\" to=\"360 782 225\" dur=\"24s\" repeatCount=\"indefinite\"/>")}</circle>'
 body+=f'<ellipse cx="782" cy="225" rx="175" ry="57" fill="none" stroke="{b}" stroke-width="2" transform="rotate(-32 782 225)"/><ellipse cx="782" cy="225" rx="165" ry="58" fill="none" stroke="#11A9C8" stroke-width="2" transform="rotate(34 782 225)"/>'
 body+=f'<g>{anim("<animateTransform attributeName=\"transform\" type=\"translate\" values=\"0 0;0 -7;0 0\" dur=\"5s\" repeatCount=\"indefinite\"/>")}<circle cx="782" cy="225" r="65" fill="url(#accent)" stroke="{C["panel"]}" stroke-width="6"/>'+icon('BrainCircuit',752,191,60,'#fff')+text(782,270,'AI CORE',13,'#fff',700,'middle')+'</g>'
 for x,y,n,col in [(680,96,'python','#3776AB'),(880,88,'react','#087EA4'),(943,221,'nodedotjs','#43853D'),(871,356,'github','#5C60A0'),(682,351,'cplusplus','#0866A6')]:
  dx=x-782;dy=y-225;ln=math.hypot(dx,dy);body+=dotline(round(782+72*dx/ln),round(225+72*dy/ln),x,y,col)+circle_icon(x,y,33,n,col,col,True)
 for x,y,r,col in [(627,48,8,'#F576D0'),(934,52,9,'#6E83FF'),(974,320,7,'#12C4B3'),(623,290,6,'#F2A13D'),(775,407,7,'#F576D0')]:body+=orb(x,y,r,col)
 body+=f'<path d="M634 415 Q760 452 941 405" stroke="#F075D3" fill="none" stroke-width="3" stroke-dasharray="20 25">{anim('<animate attributeName="stroke-dashoffset" from="0" to="90" dur="6s" repeatCount="indefinite"/>')}</path>'
 body+=text(45,450,'Undergraduate • 5th semester • Delhi NCR / Noida preferred',18,C['muted'],600)
 save('hero',1000,478,body,a,b,P['name']+' — AI / ML and full stack')
 # terminal dynamic phrases
 body=tile(20,18,960,99,'#04A6C8','#E149AF')+icon('Terminal',44,40,39,'#0FAE9C')+text(102,43,'CURRENTLY EXPLORING',15,C['muted'],700)
 phrases=P['typing']
 for i,label in enumerate(phrases):
  vals=';'.join('1' if j==i else '0' for j in range(len(phrases)))+';'+str(int(i==0))
  body+=f'<g opacity="{int(i==0)}">{text(102,86,label,31,C["text"],700)}{anim(f"<animate attributeName=\"opacity\" values=\"{vals}\" keyTimes=\"{chr(59).join(str(j/len(phrases)) for j in range(len(phrases)+1))}\" calcMode=\"discrete\" dur=\"{len(phrases)*4}s\" repeatCount=\"indefinite\"/>")}</g>'
 body+=orb(935,66,17,'#10BD92')
 save('terminal',1000,135,body,'#00A9C5','#D744AB','Rotating introduction')
 # About cards
 body=''
 for i,(heading,sub,desc,n) in enumerate([('AI & ML','Intelligent systems','ML • NLP • GenAI','BrainCircuit'),('Full-stack','Product engineering','React • Node.js • SQL','CodeXml'),('Career focus','Engineering roles','Delhi NCR / Noida','Target')]):
  x=18+i*327;a,b=pairs[i];body+=tile(x,18,310,180,a,b)+rect(x+20,38,54,54,a,15)+icon(n,x+32,50,30,'#fff')+text(x+20,124,heading,28,C['text'],700)+text(x+20,153,sub,19,C['muted'],600)+text(x+20,179,desc,16,C['muted'])
 save('about',1000,216,body,'#8755EF','#12BBC0','AI and ML, full stack and career focus')
 # Stack: all 21 skills in colorful icon tiles
 body=''
 for i,(heading,n,items) in enumerate(tech):
  x=18+(i%2)*490;y=18+(i//2)*204;a,b=pairs[i];body+=tile(x,y,474,188,a,b)
  body+=rect(x+16,y+13,42,42,a,12)+icon(n,x+25,y+22,24,'#fff')+text(x+70,y+41,heading,27,C['text'],700)
  for j,(label,ic,col) in enumerate(items):
   xx=x+16+(j%2)*224;yy=y+69+(j//2)*50;body+=pill(xx,yy,216,label,ic,col,(R/'assets/icons'/f'{ic}.svg').exists())
 save('stack',1000,630,body,'#8B5CF6','#0EA5E9','Complete technology stack')
 # Four unique feature illustrations and tech chips
 illustrations=[('Bot','#10A67B'),('ShieldCheck','#6366F1'),('ShoppingBag','#E9762F'),('CodeXml','#B83DD6')]
 pro_tech=[[('React','react','#087EA4'),('Node.js','nodedotjs','#43853D'),('Gemini','googlegemini','#7753CE'),('Socket.IO','socketdotio','#525C77')],[('React','react','#087EA4'),('FastAPI','fastapi','#009688'),('Vite','vite','#7753CE'),('scikit-learn','scikitlearn','#BF6B17')],[('React','react','#087EA4'),('JavaScript','javascript','#9C7800'),('Vite','vite','#7753CE'),('Tailwind','tailwindcss','#0D8DA8')],[('C++','cplusplus','#0866A6'),('Algorithms','Workflow','#7C43DC'),('Arrays','Layers','#DB7044'),('Practice','BookOpen','#198A8D')]]
 subtitles=['AI-powered quizzes and live multiplayer','Synthetic-data risk and chargeback demo','React frontend and reusable UI','Practice exercises and core algorithms']
 for i,p in enumerate(PROJECTS):
  a,b=pairs[[2,0,3,4][i]];n,_=illustrations[i];body=tile(16,16,968,267,a,b)+rect(36,37,60,60,a,17)+icon(n,49,50,34,'#fff')+text(114,65,p['name'],38,C['text'],700)+text(114,94,'PERSONAL PROJECT' if i==0 else 'PUBLIC REPOSITORY',15,C['muted'],700)
  body+=text(36,143,subtitles[i],23,C['text'],600)+text(36,177,'TECHNOLOGY',15,C['muted'],700)
  for j,(label,ic,col) in enumerate(pro_tech[i]):body+=pill(36+(j%2)*233,190+(j//2)*46,224,label,ic,col,(R/'assets/icons'/f'{ic}.svg').exists())
  # color illustration styled as compact product panel
  body+=rect(541,32,419,235,C['bg'],18,a)+rect(553,44,395,31,'url(#accent)',10)+text(568,65,['QUIZ ROOM','RISK INTELLIGENCE','PRODUCT UI','C++ WORKSPACE'][i],15,'#fff',700)
  if i==0:
   body+=text(573,108,'Build • Host • Play',20,C['text'],700)
   for j,(label,col) in enumerate([('A   AI-generated quiz','#7356DA'),('B   Live leaderboard','#0D9C8B'),('C   Question bank','#E27444')]):
    body+=rect(573,125+j*39,356,31,col,8)+text(587,146+j*39,label,16,'#fff',600)
  elif i==1:
   body+=icon('ShieldCheck',568,94,53,a)+text(638,112,'Explainable scoring',18,C['text'],700)+text(638,138,'Human review workflow',15,C['muted'])
   for j,h in enumerate([32,55,41,76,64,92,70]):
    body+=f'<rect x="{570+j*51}" y="{245-h}" width="26" height="{h}" rx="5" fill="{[a,b,"#18ABBA"][j%3]}">{anim(f"<animate attributeName=\"opacity\" values=\".6;1;.6\" dur=\"{3+j/4}s\" repeatCount=\"indefinite\"/>")}</rect>'
  elif i==2:
   for j,col in enumerate(['#E57B7C','#8C77E7','#1CAC9C']):
    xx=568+j*120;body+=rect(xx,96,111,141,C['panel'],12,C['line'])+rect(xx+10,107,91,76,col,9)+icon('ShoppingBag',xx+34,127,43,'#fff')+rect(xx+10,195,78,7,C['line'],3)+rect(xx+10,213,47,7,col,3)
  else:
   for j,(s,col) in enumerate([('vector<int> a = {1, 2, 3};','#08A6B2'),('for (int x : a) {','#AB68F1'),('    cout << x;', '#E29E36'),('}', '#A480E6')]):
    body+=text(573,112+j*34,s,19,col,600)
   body+=f'<rect x="573" y="230" width="12" height="4" rx="2" fill="{b}">{anim(chr(60)+'animate attributeName="opacity" values="1;0;1" dur="1.8s" repeatCount="indefinite"/'+chr(62))}</rect>'
  body+=f'<circle cx="939" cy="59" r="5" fill="#fff">{anim("<animate attributeName=\"opacity\" values=\".25;1;.25\" dur=\"2.5s\" repeatCount=\"indefinite\"/>")}</circle>'
  save(f'project-{i+1}',1000,300,body,a,b,p['name']+' — conceptual visual')
 # Career cards
 body=''
 for i,(label,desc,n) in enumerate([('FOUNDATIONS','C++ · DSA · Python','Layers'),('BUILDING','Full stack · ML · Cloud','Rocket'),('EXPLORING','NLP · Deep Learning · GenAI','Sparkles')]):
  x=18+i*327;a,b=pairs[i];body+=tile(x,18,310,145,a,b)+circle_icon(x+36,54,22,n,a,a)+text(x+70,62,label,19,C['text'],700)+text(x+18,117,desc,18,C['muted'],500)
 save('journey',1000,181,body,'#7657EA','#E14B98','Learning and career direction')
 # Varanasi image is a standalone native README image, with a themed animated caption.
 body=tile(18,18,964,116,'#E79B38','#D65877')+rect(37,35,79,78,'#CF7540',20)+icon('Globe',56,54,42,'#fff')+text(139,60,'Made with curiosity from Varanasi',31,C['text'],700)+text(139,96,'BENARAS, INDIA  ·  ROOTED IN CULTURE, BUILDING FOR THE FUTURE',16,C['muted'],600)+orb(935,77,17,'#E99B44')
 save('varanasi',1000,152,body,'#E89937','#D95785','Made with curiosity from Varanasi')
 body=tile(18,18,964,119,'#8052E6','#0EB9A4')+text(44,60,'Always learning. Always building.',34,C['text'],700)+text(44,101,'Always evolving.  ·  Let’s connect',25,C['muted'],600)
 body+=circle_icon(786,80,25,'github','#555A85','#555A85',True)+circle_icon(918,80,25,'instagram','#D53A78','#D53A78',True)
 body+=f'<circle cx="852" cy="80" r="25" fill="#0967B7"/>'+text(852,89,'in',25,'#fff',700,'middle')
 save('footer',1000,155,body,'#8A53E7','#12BDA5','Always learning. Always building. Always evolving.')
# Standalone clickable link badges (the image itself is wrapped by a README hyperlink).
for ident,label,col,brand in [('github','GitHub','#323A69','github'),('linkedin','LinkedIn','#0967B7','linkedin'),('repos','Repositories','#8351DE','Boxes'),('instagram','Instagram','#C63B85','instagram')]:
 if ident=='linkedin':
  symbol='<text x="20" y="32" fill="white" font-family="Arial" font-size="25" font-weight="700">in</text>'
 else:symbol=icon(brand,16,12,28,'#fff',brand!='Boxes')
 content=rect(1,1,178,48,col,15)+symbol+text(54,31,label,17,'#fff',700)+f'<rect x="2" y="2" width="176" height="46" rx="14" fill="none" stroke="#fff" opacity=".7" stroke-dasharray="18 430">{anim("<animate attributeName=\"stroke-dashoffset\" from=\"0\" to=\"-448\" dur=\"9s\" repeatCount=\"indefinite\"/>")}</rect>'
 (D/f'social-{ident}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="180" height="50" viewBox="0 0 180 50" role="img"><title>{label}</title>{content}</svg>')
