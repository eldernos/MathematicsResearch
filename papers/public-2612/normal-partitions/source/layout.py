from pathlib import Path
import os,re,sys,math
from datetime import datetime,timezone
w=Path(__file__).parent
os.environ['MPLCONFIGDIR']=str(w/'mpl')
import matplotlib as mpl
mpl.use('Agg')
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.font_manager import FontProperties
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.backends.backend_agg import FigureCanvasAgg
from functools import lru_cache
mpl.rcParams.update({'pdf.fonttype':42,'mathtext.fontset':'stix','pdf.compression':7,'text.hinting':'none'})
W,H=595.276,841.89; L=73; U=W-2*L
ink='#12394D';body='#131D22';teal='#07675F';gray='#415663';rule='#B2C7C7';light='#F1F6F5'
def prop(sz=11.6,font='r'):
 return FontProperties(family='DejaVu Sans' if font in ('s','h') else 'STIXGeneral',weight='bold' if font in ('h','b') else 'normal',size=sz)
def begin(name,title):
 global dest
 dest=PdfPages(name,metadata={'Title':title,'Author':'Christopher Anderson','Subject':'Mathematics / Number theory','CreationDate':datetime(2026,12,15,tzinfo=timezone.utc)})
def text(x,y,s,sz=11.6,font='r',col=body,align='left'):
 f.text(x/W,1-y/H,s,fontproperties=prop(sz,font),color=col,va='baseline',ha=align)
def line(y,width=.55,color=rule):
 f.add_artist(Line2D([L/W,1-L/W],[1-y/H]*2,lw=width,color=color,transform=f.transFigure))
def box(y,h):
 f.add_artist(Rectangle((L/W,1-(y+h)/H),U/W,h/H,facecolor=light,lw=0,transform=f.transFigure,zorder=-1))
def page(n,small,prime=False):
 global y,f,can,ren,num
 num=n;f=Figure(figsize=(W/72,H/72),dpi=144,facecolor='white');can=FigureCanvasAgg(f);ren=can.get_renderer()
 text(L,49,'THE PRIME DECIMAL' if prime else 'NORMAL PARTITIONS',9,'s',ink)
 text(W-L,49,small,9,'s',teal,'right');line(60,.8,teal)
 line(785);text(L,802,'Christopher Anderson     /     December 2026',8.4,'s',gray);text(W-L,802,str(n),9,'s',ink,'right')
 y=92
@lru_cache(None)
def width(t,sz,font):
 return ren.get_text_width_height_descent(t,prop(sz,font),True if '$' in t else False)[0]/2
def para(s,sz=12.1,lead=16.65,gap=9,font='r',col=body):
 global y
 s=' '.join(s.split());t=''
 tokens=re.findall(r'(?:\$[^$]*\$|[^\s$]+)+',s)
 assert ' '.join(tokens)==s,s
 for k in tokens:
  u=t+' '+k if t else k
  if width(u,sz,font)>U-3:
   text(L,y,t,sz,font,col);y+=lead;t=k
  else:t=u
 if t:text(L,y,t,sz,font,col);y+=lead
 y+=gap
def eq(s,sz=13,pad=6):
 global y
 ss='$'+s+'$'
 assert width(ss,sz,'r')<U,ss
 a,b,c=ren.get_text_width_height_descent(ss,prop(sz,'r'),True)
 y+=max(0,(b-c)/2-10)+pad-3
 text(W/2,y,ss,sz,'r',ink,'center')
 y+=max(2,c/2)+14+pad
def sec(s,sz=15):
 global y
 assert width(s,sz,'b')<U,s
 y+=6;text(L,y,s,sz,'b',teal);y+=22
def title(s,sz=21):
 global y
 assert width(s,sz,'b')<U,s
 text(L,y,s,sz,'b',ink);y+=sz+3
def end():
 print('page',num,'bottom',int(y-20))
 if y>794:print('OVERFULL',num,y)
 for t in f.texts:
  b=t.get_window_extent(ren)
  if b.x1>2*(W-L+3) or b.x0<2*(L-3):print('width',num,t.get_text()[:80],b.x0/2,b.x1/2)
 dest.savefig(f)
def run(path):
 exec(Path(path).read_text(encoding='utf-8-sig'),globals())
 dest.close()
if __name__=='__main__':run(sys.argv[1])



