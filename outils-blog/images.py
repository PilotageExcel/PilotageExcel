# Usage : python3 images.py lots/AAAA-MM-JJ-images.py
import sys,os
ICI=os.path.dirname(os.path.abspath(__file__))
import math
N,D,G,L,O,R,W,M='#14305a','#0d2140','#0f7b55','#8fd3b8','#d3a14b','#b5382a','#ffffff','#e8f4ee'
S={}
def T(x,y,t,s=40,c=N,w=600,a='middle'):return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{a}">{t}</text>'
def B(x,y,w,h,c,r=14,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
def C(x,y,r,c,e=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
def P(d,c,e=''):return f'<path d="{d}" fill="{c}" {e}/>'
def LN(d,c,w=6,e=''):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def coin(x,y,r=34):return C(x,y,r,'#b98535')+C(x,y-4,r,O)+C(x,y-4,r*.74,'none','stroke="#f3d9a4" stroke-width="3"')+T(x,y+r*.3-2,'€',r*1.05,D,800)
def cover(k,s):S[k]=(1200,675,f'<rect width="1200" height="675" fill="{N}"/><circle cx="980" cy="120" r="420" fill="#1a3b6b"/><circle cx="120" cy="640" r="260" fill="#1a3b6b"/>'+s)
def sch(k,t,s,h=760):S[k]=(1200,h,f'<rect width="1200" height="{h}" fill="#f5f9f7"/>'+T(60,82,t,42,N,700,'start')+s)
exec(open(sys.argv[1]).read())
from playwright.sync_api import sync_playwright
from PIL import Image
import io,os
O_=os.path.join(ICI,'..','site','assets','blog','');os.makedirs(O_,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=br.new_page()
    for k,(w,h,x) in S.items():
        g.set_viewport_size({'width':w,'height':h});g.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block" font-family="Poppins">{x}</svg>')
        Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(O_+k+'.webp',quality=86,method=6)
fs=list(S);cw=600
def sheet(ks,o):
    I=[Image.open(O_+k+'.webp') for k in ks];Z=Image.new('RGB',(3*610,-(-len(I)//3)*390),'gray')
    for i,m in enumerate(I):m.thumbnail((600,380));Z.paste(m,((i%3)*610,(i//3)*390))
    Z.save(o)
sheet([k for k in fs if S[k][1]==675],'/tmp/couvertures.jpg');sheet([k for k in fs if S[k][1]!=675],'/tmp/schemas.jpg')
