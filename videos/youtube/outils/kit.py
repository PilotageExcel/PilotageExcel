"""python kit.py <module> data|texte|film  ; module: META, S"""
import sys,json,re,importlib,openpyxl,datetime as D,bisect,os,subprocess
from openpyxl.utils import get_column_letter as L, column_index_from_string as CI
MC=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']
def dit(x):
    from num2words import num2words as nw
    x=x.replace('B2B','B§B');x=re.sub(r'(\d) (?=\d{3})',r'\1',x);x=re.sub(r'\b1er\b','premier',x)
    def f(m):
        a,b=m[1],m[2]
        if b:return nw(int(a),lang='fr')+' virgule '+('zéro ' if b[0]=='0' and len(b)>1 else '')+nw(int(b),lang='fr')
        return nw(int(a),lang='fr')
    x=re.sub(r'(\d+)(?:,(\d+))?',f,x)
    x=re.sub(r'(^|[.?!] )([a-z])',lambda m:m[1]+m[2].upper(),x)
    for a,b in((' %',' pour cent'),('pilotageexcel.fr','pilotage excel point F R'),('’',"'"),('TVA','T.V.A.'),('TTC','T.T.C.'),('BFR','B.F.R.'),('CSV','C.S.V.'),('B§B','B2B'),('un opérations','une opérations')):x=x.replace(a,b)
    return x
def col(c):
    r=getattr(c,'rgb',None);return '#'+r[2:] if isinstance(r,str) and len(r)==8 and r!='00000000' else None
def fmt(x,c,court):
    if x is None:return ''
    if isinstance(x,D.datetime):return x.strftime('%d/%m/%Y')
    if isinstance(x,bool):return str(x)
    if isinstance(x,(int,float)):
        nf=c.number_format or ''
        if '%' in nf:return ('−' if x<0 else '')+f'{abs(x)*100:.1f}'.replace('.',',')+' %'
        if '€' in nf or (abs(x)>=1000 and not 1990<x<2100):return '-' if round(x)==0 else ('−' if x<0 else '')+f'{abs(x):,.0f}'.replace(',',' ')+(' €' if '€' in nf else '')
        return str(int(x)) if float(x).is_integer() else f'{x:.2f}'.replace('.',',')
    return str(x).replace('10,000','10 000')
def data(mod):
    M=importlib.import_module(mod);ME=M.META;W={};out={}
    for key,c in ME['sheets'].items():
        f=c.get('file',ME.get('file'))
        if f not in W:W[f]=(openpyxl.load_workbook(f.replace('/calc/','/')),openpyxl.load_workbook(f,data_only=True))
        w,v=W[f][0][c.get('sheet',key)],W[f][1][c.get('sheet',key)]
        cols=[CI(x) for x in c['cols']] if 'cols' in c else list(range(1,c['mc']+1));rows=c.get('rows') or list(range(1,c['mr']+1))
        cw=c.get('cw') or [round((w.column_dimensions[L(x)].width if L(x) in w.column_dimensions and w.column_dimensions[L(x)].width else 11)*7.2+5) for x in cols]
        if 'A' in c:cw[0]=c['A']
        if 'w' in c:cw=[cw[0]]+[c['w']]*(len(cw)-1)
        mg={str(m).split(':')[0]:m for m in w.merged_cells.ranges};hid={q.coordinate for m in w.merged_cells.ranges for r in w[str(m)] for q in r}-set(mg)
        ov=c.get('txt',{});cells=[]
        for ri,r in enumerate(rows,1):
            for ci,k0 in enumerate(cols,1):
                x=w.cell(r,k0);k=x.coordinate
                if k in hid:continue
                a=v[k].value;t=ov[k] if k in ov else fmt(a,x,0)
                bg=col(x.fill.fgColor) if x.fill.fill_type else None;fc=col(x.font.color) if x.font.color else None
                if isinstance(a,(int,float)) and not isinstance(a,bool) and a<0:fc='#C00000'
                if bg and int(bg[1:3],16)*.3+int(bg[3:5],16)*.59+int(bg[5:7],16)*.11<110:fc='#FFFFFF'
                al=x.alignment.horizontal or ('right' if isinstance(a,(int,float,D.datetime)) else 'left')
                if al not in('right','center'):al='left' if not isinstance(a,(int,float,D.datetime)) else 'right'
                bd=bool((x.border.left and x.border.left.style) or (x.border.bottom and x.border.bottom.style))
                if not(t or bg or bd):continue
                o=dict(k=k,r=ri,c=ci,t=t,bg=bg,fc=fc,b=bool(x.font.b),i=bool(x.font.i),s=min(x.font.sz or 10,16),al=al,bd=bool(bd))
                if k in mg:o['cs']=max(1,min(len(cols),mg[k].max_col-cols[0]+1)-ci+1)
                cells.append(o)
        rh=[(c.get('rh') or {}).get(r,24) for r in rows]
        out[key]=dict(cw=cw,rh=rh,cells=cells,rn=rows,cl=[L(x) for x in cols],f=c.get('head',0),fz=c.get('fz',0),mr=c.get('mrow',0),nom=c.get('nom',key),jr=c.get('journal',0),fm=c.get('fm') or {})
    al=json.load(open(f'{mod}.json')) if os.path.exists(f'{mod}.json') else None;S=M.S;seg=[];t=0
    if al:
        A=al['seg'];sta=[max(0,a[0][1]-.22) for a in A];sta[0]=0
    for n,(tx,ch,ev) in enumerate(S):
        if al:
            m=[];[m.append(x) for x in A[n] if not m or x[0]>m[-1][0]];st=sta[n];en=sta[n+1] if n+1<len(S) else al['total']
        else:
            st=t;d=len(re.sub(r'(\d) (\d{3})',r'\1mil \2ce',tx).split())/2.75+.7;en=st+d;m=[[q.start(),st+(d-.6)*q.start()/len(tx)] for q in re.finditer(r'\S+',tx)];t=en
        def at(i):
            k=[x[0] for x in m];b=max(0,bisect.bisect_right(k,i)-1)
            return m[b][1]+(m[b+1][1]-m[b][1])*(i-m[b][0])/(m[b+1][0]-m[b][0]) if b+1<len(m) else m[b][1]
        es=[]
        for a,*e in ev:
            assert a in tx,(n,a);es.append([(max(st+.02,at(tx.index(a))-.12) if a else st)]+e)
        seg.append(dict(t=st,d=en-st,tx=tx,ch=ch,ev=es,m=m))
    dur=(al['total'] if al else t)+.8
    json.dump(dict(sheets=out,tabs=ME['tabs'],seg=seg,ov=ME['ov'],dur=dur,mo=MC,pied=ME.get('pied','Exemple fictif')),open(f'{mod}.data.json','w'),ensure_ascii=False);return dur
def page(p,mod):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1920,'height':1080})
    g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.set_content(open('/tmp/yt/kit.html').read().replace('__DATA__',open(f'{mod}.data.json').read()));g.evaluate('document.fonts.ready');g.evaluate('seek(0)');g.wait_for_timeout(300);return b,g
def planche(mod,a=0,z=99,fr=(.55,.97)):
    from playwright.sync_api import sync_playwright;from PIL import Image;import io
    DD=json.load(open(f'{mod}.data.json'));ts=[s['t']+s['d']*f for s in DD['seg'][a:z] for f in fr]
    with sync_playwright() as p:
        b,g=page(p,mod);W=Image.new('RGB',(4*600,-(-len(ts)//4)*338))
        for i,t in enumerate(ts):g.evaluate(f'seek({t})');W.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((597,336)),((i%4)*600,(i//4)*338))
        W.save(f'{mod}.jpg',quality=86);b.close()
def part(mod,k,n=2):
    from playwright.sync_api import sync_playwright
    N=int(json.load(open(f'{mod}.data.json'))['dur']*25);a,b=N*k//n,N*(k+1)//n
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{mod}.p{k}.mp4'],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        br,g=page(p,mod)
        J=None
        for i in range(a,b):
            if g.evaluate(f'(()=>{{seek({i/25});const h=document.body.innerHTML;if(h===window._h)return 0;window._h=h;return 1}})()') or J is None:J=g.screenshot(type='jpeg',quality=92)
            ff.stdin.write(J)
        br.close()
    ff.stdin.close();ff.wait()
def film(mod):
    ps=[subprocess.Popen([sys.executable,'/tmp/yt/kit.py',mod,'part',str(k)]) for k in(0,1)];[p.wait() for p in ps]
    open(f'{mod}.l','w').write(f'file {mod}.p0.mp4\nfile {mod}.p1.mp4\n')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{mod}.l','-i',f'{mod}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{mod}.mp4'],check=True);print('FINI',mod)
if __name__=='__main__':
    m,c=sys.argv[1:3]
    if c=='data':print(m,round(data(m),1),'s')
    if c=='planche':data(m);planche(m,*map(int,sys.argv[3:5]))
    if c=='texte':
        P=[dit(x[0]) for x in importlib.import_module(m).S];t=' '.join(P);print(len(t));print(t)
    if c=='part':part(m,int(sys.argv[3]))
    if c=='film':data(m);film(m)
