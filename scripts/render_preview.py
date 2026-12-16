"""Optional static preview renderer: requires Inkscape and Pillow. No browser screenshot is claimed."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from html.parser import HTMLParser
import subprocess, tempfile
R=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.items=[];self.tag=None;self.buf='';self.img=False;self.skip=False
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='details':self.skip=True;self.items.append(('p','▸ Development activity and language breakdown'))
  if self.skip:return
  if t in ('h1','h2','h3','p','li'):self.tag=t;self.buf=''
  if t=='br':self.buf+='\n'
  if t=='img':
   if 'social-' in a['src']:
    if self.items and self.items[-1][0]=='social': self.items[-1][1].append(a['src'])
    else: self.items.append(('social',[a['src']]))
   else: self.items.append(('img',a['src']))
 def handle_data(self,d):
  if self.tag and not self.skip:self.buf+=d
 def handle_endtag(self,t):
  if t=='details':self.skip=False
  if t==self.tag and not self.skip:
   if self.buf.strip():self.items.append((t,self.buf.strip()))
   self.tag=None
p=Parser();p.feed((R/'README.md').read_text())
for mode in ('dark','light'):
 for device,w in [('desktop',1100),('mobile',390)]:
  bg='#0d1117' if mode=='dark' else '#ffffff';fg='#e6edf3' if mode=='dark' else '#1f2328';line='#30363d' if mode=='dark' else '#d1d9e0'
  pad=92 if device=='desktop' else 16; inside=w-2*pad
  im=Image.new('RGB',(w,10000),bg);d=ImageDraw.Draw(im);y=24
  fonts='/usr/share/fonts/truetype/dejavu/'
  def font(size,bold=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'),size)
  for kind,content in p.items:
   if kind=='social':
    aw=min(168,(inside-16)//len(content)); start=pad+(inside-aw*len(content)-8*(len(content)-1))//2
    for idx,src in enumerate(content):
     with tempfile.TemporaryDirectory() as tmp:
      target=Path(tmp)/'render.png';subprocess.run(['inkscape',str(R/src),'--export-filename='+str(target)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
      badge=Image.open(target).convert('RGBA');badge=badge.resize((aw,round(aw*badge.height/badge.width)),Image.Resampling.LANCZOS);im.paste(badge,(start+idx*(aw+8),y),badge)
    y+=badge.height+14;continue
   if kind=='img':
    src=R/content.replace('-light.svg',f'-{mode}.svg')
    with tempfile.TemporaryDirectory() as tmp:
     target=Path(tmp)/'render.png'
     if src.suffix=='.svg':
      subprocess.run(['inkscape',str(src),'--export-filename='+str(target)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
     else: target=src
     asset=Image.open(target).convert('RGBA');asset=asset.resize((inside,round(inside*asset.height/asset.width)),Image.Resampling.LANCZOS);im.paste(asset,(pad,y),asset);y+=asset.height+14
    continue
   size={'h1':24,'h2':21,'h3':18,'p':14,'li':14}[kind] if device=='mobile' else {'h1':28,'h2':23,'h3':19,'p':16,'li':16}[kind]
   f=font(size,kind.startswith('h'));y+=8 if kind.startswith('h') else 3
   if kind=='li':content='• '+content
   for paragraph in content.split('\n'):
    row=''
    for word in paragraph.split():
     trial=(row+' '+word).strip()
     if d.textlength(trial,font=f)>inside and row:
      d.text((pad,y),row,font=f,fill=fg);y+=size+8;row=word
     else:row=trial
    if row:d.text((pad,y),row,font=f,fill=fg);y+=size+8
   if kind=='h2':d.line((pad,y,pad+inside,y),fill=line,width=1);y+=8
   y+=8
  im.crop((0,0,w,y+24)).save(R/'preview'/f'{device}-{mode}.png',optimize=True)
