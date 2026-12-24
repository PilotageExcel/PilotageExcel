# 1 cout matiere : assiette-jauge
def arc(cx,cy,r,a,b):
    p=lambda t:(cx+r*math.sin(math.radians(t)),cy-r*math.cos(math.radians(t)))
    x,y=p(a);u,v=p(b);return f'M{x:.1f} {y:.1f}A{r} {r} 0 {int(b-a>180)} 1 {u:.1f} {v:.1f}'
leaf=lambda x,y,r,k=1:f'<g transform="translate({x} {y}) rotate({r}) scale({k})"><path d="M0 0C30-46 96-46 124 0C96 46 30 46 0 0Z" fill="#2f9e73"/><path d="M6 0H112" stroke="#bfe6d5" stroke-width="4"/></g>'
tom=lambda x,y,r:C(x,y,r,'#c8432f')+C(x,y,r*.78,'#e2705c')+''.join(f'<ellipse cx="{x+r*.42*math.cos(t)}" cy="{y+r*.42*math.sin(t)}" rx="{r*.2}" ry="{r*.13}" fill="#f6c9a5" transform="rotate({math.degrees(t)} {x+r*.42*math.cos(t)} {y+r*.42*math.sin(t)})"/>' for t in(0,2.09,4.19))
s=B(60,590,1080,20,D,10)+C(600,340,262,'#0b1c37','opacity=".45"')+C(600,328,258,W)+LN(arc(600,328,226,0,359.9),'#dfe9e5',44,'stroke-linecap="butt"')+f'<path d="{arc(600,328,226,0,119)}" fill="none" stroke="{O}" stroke-width="44"/>'+C(600,328,176,'#f4f8f6')
s+=leaf(520,290,-35,1.05)+leaf(560,400,20,.95)+tom(545,395,52)+tom(650,268,44)
s+='<path d="M560 330C590 280 690 290 706 338C716 384 640 420 592 398C560 384 545 356 560 330Z" fill="#c98a4b"/><path d="M590 340L640 316M606 366L672 334M630 386L690 356" stroke="#8d5a2b" stroke-width="7" stroke-linecap="round"/>'
s+='<g fill="#dbe6ea"><rect x="242" y="300" width="22" height="260" rx="11"/><path d="M212 110h10v120h12V110h10v120h12V110h10v120h12V110h10v130c0 46-20 66-38 66s-38-20-38-66z"/><rect x="940" y="320" width="22" height="240" rx="11"/><path d="M930 110c40 20 52 90 48 222h-46z"/></g>'
s+=f'<g transform="rotate(7 1060 420)">{B(1000,330,140,190,W,8)}{B(1020,356,100,10,"#c9d6de",5)}{B(1020,382,70,10,"#c9d6de",5)}{B(1020,408,86,10,"#c9d6de",5)}{T(1070,476,"33 %",40,R,800)}</g>'
cover('cout-matiere-restaurant-excel',s)
# 2 rentable sans tresorerie : deux reservoirs
def tank(x,h,c,lab,val,col):
    y0=520
    return B(x,150,270,378,'#ffffff',26,'opacity=".14"')+f'<clipPath id="k{x}"><rect x="{x+12}" y="162" width="246" height="354" rx="18"/></clipPath><g clip-path="url(#k{x})"><path d="M{x} {y0-h}q34-22 68 0t68 0t68 0t68 0v{h+20}H{x}z" fill="{c}"/></g>'+B(x,150,270,378,'none',26,f'stroke="{W}" stroke-width="7"')+T(x+135,110,lab,38,W,700)+T(x+135,366,val,44,col,800)
s=tank(170,300,G,'Résultat','+ 3 000 €',W)+tank(760,54,R,'Trésorerie','− 7 000 €','#ffb4a6')
s+=f'<g transform="translate(600 300)">'+''.join(f'<g transform="translate({-78+i*14} {-90+i*22}) rotate({-6+i*5})">{B(0,0,140,176,W,8,"stroke=%s stroke-width=%s"%(chr(34)+"#c4d1da"+chr(34),chr(34)+"2"+chr(34)))}{B(18,22,70,10,G,5)}{B(18,48,104,8,"#cbd8de",4)}{B(18,68,90,8,"#cbd8de",4)}{B(18,88,104,8,"#cbd8de",4)}</g>' for i in range(3))+f'<g transform="rotate(-12 0 60)">{B(-74,52,178,54,"none",8,"stroke=%s stroke-width=%s"%(chr(34)+O+chr(34),chr(34)+"6"+chr(34)))}{T(15,90,"À 60 JOURS",25,"#a87320",800)}</g></g>'
s+=''.join(coin(805+i*76,590,28) for i in range(3))+T(305,602,'Facturé, pas encore encaissé',26,'#cfe0ee',500)
cover('rentable-sans-tresorerie',s)
# 3 marge / marque : etiquette
s=f'<g transform="translate(600 330) rotate(-8)"><path d="M-330-120H230L340 0L230 120H-330Q-350 120-350 100V-100Q-350-120-330-120Z" fill="{W}"/><path d="M-330-120H-14V120H-330Q-350 120-350 100V-100Q-350-120-330-120Z" fill="#c9d8e4"/><path d="M-14-120H230L340 0L230 120H-14Z" fill="{G}"/>{C(262,0,24,N)}{T(-182,8,"60 €",92,N,800)}{T(-182,62,"coût d’achat",32,N,500)}{T(110,8,"40 €",92,W,800)}{T(110,62,"marge",32,W,500)}</g>'
s+=LN('M850 285C930 190 1010 160 1130 60',O,8)
s+=f'<g>{B(120,70,330,104,D,20)}{T(285,136,"66,7 % ou 40 % ?",36,O,700)}</g>'+''.join(coin(150+i*8,600-i*22,40) for i in range(4))+''.join(coin(270+i*4,600-i*22,40) for i in range(2))
s+=f'<g transform="translate(860 470)">{B(0,0,230,150,W,16)}{B(20,18,190,40,M,8)}{T(198,49,"40 ÷ 60",30,N,700,"end")}'+''.join(B(20+i*50,72+j*36,40,26,[O if i==3 else "#c9d8e4"][0],6) for i in range(4) for j in range(2))+'</g>'
cover('taux-de-marge-taux-de-marque',s)
# 4 stocks : rayonnage
def box(x,y,w,h,c,t=''):return B(x,y,w,h,c,8)+B(x+w*.42,y,w*.16,h,'#ffffff',0,'opacity=".28"')+B(x+12,y+h-30,w*.3,14,'#ffffff',4,'opacity=".7"')
s=''.join(B(x,90,18,520,'#9fb6c9',4) for x in(140,1042))+''.join(B(130,y,940,18,'#c9d8e4',4) for y in(232,404,582))
row=lambda y,c,W_:''.join(box(180+sum(w+14 for w,_ in W_[:i]),y-h,w,h,c) for i,(w,h) in enumerate(W_))
s+=row(232,G,[(120,84),(150,110)])+row(404,O,[(130,96),(110,124),(160,90),(120,110)])+row(582,R,[(130,124),(150,96),(120,130),(140,108)])
for y,t,c in((170,'30 jours',L),(342,'61 jours','#f0cf94'),(520,'152 jours','#ffb4a6')):s+=B(866,y-44,168,66,D,14)+T(950,y+3,t,32,c,800)
s+='<g stroke="#ffffff" stroke-width="4" opacity=".55" fill="none"><path d="M180 452L240 452M180 452L180 500M180 452Q214 470 214 500M180 480Q204 476 208 452"/></g>'
cover('rotation-stock-commerce-excel',s)
# 5 embauche
def per(x,c,sk,k=1,o=1):return f'<g transform="translate({x} 0) scale({k})" opacity="{o}">{C(0,250,52,sk)}<path d="M-96 440C-96 350-56 316 0 316S96 350 96 440Z" fill="{c}"/></g>'
s=per(230,G,'#e7b48c')+f'<path d="M178 246C176 186 284 182 282 246C262 222 214 220 178 246Z" fill="#3b2a20"/>'+per(440,'#2f5f93','#9c6b4a')+'<path d="M388 244C384 190 496 188 492 244C470 214 420 214 388 244Z" fill="#1d1511"/>'
s+=f'<g fill="none" stroke="{O}" stroke-width="7" stroke-dasharray="18 14" stroke-linecap="round"><circle cx="680" cy="250" r="52"/><path d="M584 440C584 350 624 316 680 316S776 350 776 440"/></g>'+T(680,400,'?',74,O,800)
s+=B(110,440,700,26,'#c9d8e4',8)+B(150,466,20,130,'#9fb6c9',4)+B(750,466,20,130,'#9fb6c9',4)+''.join(B(x,384,110,58,D,8)+B(x-10,436,130,10,'#e6eef3',4) for x in(175,385))
s+=''.join(B(880+i*52,590-h,38,h,c,6) for i,(h,c) in enumerate([(40,R),(120,R),(210,O),(300,G),(360,G)]))+LN('M866 300H1140',W,5,'stroke-dasharray="14 12"')+T(1000,268,'seuil : 10 jours',28,W,600)+B(866,590,274,8,'#9fb6c9',4)
cover('embaucher-calcul-rentabilite',s)
# ---- schemas
# 1a cascade
v=[('Mai',0,14500,N),('Prix',14500,700,O),('Pertes',15200,600,R),('Portions',15800,500,R),('Menu',16300,200,O),('Juin',0,16500,N)];s='';b=13000;q=lambda e:640-(e-b)*.135
for i,(n,a,h,c) in enumerate(v):
    x=70+i*182;y=q(a+h);y2=q(max(a,b));s+=B(x,y,150,y2-y,c,8)+T(x+75,y-18,f'{h:,}'.replace(',',' ')+' €' if a==0 else f'+ {h} €',34,N,700)+T(x+75,696,n,36,N,600)
    if i<5:s+=LN(f'M{x+150} {q(a+h)}H{x+182}','#8aa0b3',3)
sch('cout-matiere-ecart','D’où viennent les 2 000 € de plus ?',s+B(60,640,1080,4,'#8aa0b3',2)+T(60,738,'Chiffre d’affaires identique : 50 000 € HT. L’axe démarre à 13 000 €. Exemple fictif.',26,'#4b5d74',400,'start'))
# 1b plat
s='';tot=0;x=60
for n,p,c in(('Volaille',2.6,N),('Légumes',.9,G),('Accomp.',.6,'#4f8fb8'),('Sauce',.5,O)):
    w=p/16*1080;s+=B(x,150,w,150,c,0);x+=w;tot+=p
s+=B(x,150,1140-x,150,'#dce8e3',0)+T((x+1140)/2,240,'Reste 11,40 €',46,N,800)+T((60+x)/2,350,'4,60 € de matières',36,N,700)
for i,(n,p,c) in enumerate((('Volaille','2,60 €',N),('Légumes','0,90 €',G),('Accompagnement','0,60 €','#4f8fb8'),('Sauce','0,50 €',O))):
    X=60+(i%2)*560;Y=420+(i//2)*70;s+=B(X,Y-32,38,38,c,8)+T(X+56,Y,f'{n} : {p}',36,N,500,'start')
s+=B(60,560,1080,120,N,18)+T(600,636,'4,60 ÷ 16,00 = 28,75 % de coût matière',46,W,700)
sch('cout-matiere-plat','Un plat vendu 16 € HT',s+T(60,730,'Prix affiché : 17,60 € TTC, avec une TVA à 10 %. Exemple fictif.',26,'#4b5d74',400,'start'))
# 2a courbe
def line(vals,x0,dx,y):return 'M'+'L'.join(f'{x0+i*dx} {y(v)}' for i,v in enumerate(vals))
A=[8000,1000,-6000,-3000,0];Bq=[8000,4000,0,3000,6000];y=lambda v:400-v*.029
s=B(150,y(0)-2,990,4,'#5b6f84',2)+T(140,y(0)+12,'0 €',30,'#4b5d74',500,'end')
for i,n in enumerate(('Départ','Mois 1','Mois 2','Mois 3','Mois 4')):s+=T(200+i*225,700,n,34,N,600)
s+=LN(line(A,200,225,y),R,9)+LN(line(Bq,200,225,y),G,9)
f=lambda v:(('− ' if v<0 else '')+f'{abs(v):,}'.replace(',',' '))
for i,v in enumerate(A):s+=C(200+i*225,y(v),12,R)+(T(200+i*225-(80 if i==1 else 0),y(v)+(14 if i==1 else 52),f(v),34,R,700) if i else '')
for i,v in enumerate(Bq):s+=C(200+i*225,y(v),12,G)+T(200+i*225,y(v)-28,f(v),34,G,700)
s+=B(620,128,34,34,G,8)+T(668,157,'Avec 30 % d’acompte',34,N,600,'start')+B(620,180,34,34,R,8)+T(668,209,'Sans acompte',34,N,600,'start')
sch('tresorerie-acompte','Solde en fin de mois, client à 60 jours',s+T(60,744,'10 000 € facturés et 7 000 € de charges chaque mois. Hors TVA, exemple fictif.',26,'#4b5d74',400,'start'))
# 2b frise
s=''
for i,(a,bb,c) in enumerate((('Jour 1','Vous réalisez la mission',N),('Jour 5','Vous payez vos achats',R),('Jour 30','Vous payez les salaires',R),('Jour 35','Vous payez les cotisations',R),('Jour 60','Le client vous règle',G))):
    Y=160+i*112;s+=C(110,Y,28,c)+(LN(f'M110 {Y+38}V{Y+74}','#9fb6c9',8) if i<4 else '')+T(170,Y+13,a,40,c,800,'start')+T(380,Y+13,bb,40,N,500,'start')
sch('decalage-encaissement','Vous payez trois fois avant d’être payé',s+T(60,730,'Dates données à titre d’exemple : reportez les vôtres.',26,'#4b5d74',400,'start'))
# 3a deux calculs
def pan(x,c,t,a,bq,r,n):return B(x,130,520,530,W,24,'stroke="#d5e2dd" stroke-width="3"')+T(x+260,205,t,44,c,800)+T(x+260,300,a,60,N,700)+B(x+110,328,300,6,N,3)+T(x+260,398,bq,60,N,700)+T(x+260,452,n,32,'#4b5d74',500)+B(x+40,500,440,120,c,18)+T(x+260,582,r,64,W,800)
sch('marge-ou-marque','La même marge, deux taux',pan(60,G,'Taux de marge','40 €','60 €','66,7 %','rapporté au coût d’achat')+pan(620,N,'Taux de marque','40 €','100 €','40 %','rapporté au prix de vente')+T(60,722,'Produit acheté 60 € HT et vendu 100 € HT. Exemple fictif.',26,'#4b5d74',400,'start'))
# 3b erreur prix
def bar(yy,t,ach,mar,tot,c,n):
    k=9.6;return T(60,yy-22,t,38,N,700,'start')+B(60,yy,ach*k,120,'#c9d8e4',0)+T(60+ach*k/2,yy+76,f'{ach} €',44,N,700)+B(60+ach*k,yy,mar*k,120,c,0)+T(60+ach*k+mar*k/2,yy+76,f'{mar} €',44,W,800)+T(76+tot*k,yy+76,f'{tot} €',44,N,800,'start')+T(60,yy+168,n,34,c,700,'start')
sch('erreur-de-prix','Viser 40 % de marque : l’erreur à 16 €',bar(190,'Achat × 1,40',60,24,84,R,'Taux de marque réel : 28,6 %')+bar(460,'Achat ÷ 0,60',60,40,100,G,'Taux de marque réel : 40 %')+T(60,722,'Prix hors taxes, coût d’achat de 60 €. Exemple fictif.',26,'#4b5d74',400,'start'))
# 4a durée
s=''
for i,(n,j,c) in enumerate((('Accessoires',30,G),('Textile',61,O),('Décoration',152,R))):
    Y=170+i*165;s+=T(60,Y,n,40,N,700,'start')+B(60,Y+22,j*5.9,80,c,12)+T(80+j*5.9,Y+78,f'{j} jours',44,N,800,'start')
sch('duree-stock','Combien de jours dort chaque famille ?',s+T(60,722,'Stock moyen ÷ coût des ventes × 365. Exemple fictif.',26,'#4b5d74',400,'start'))
# 4b reappro
s=LN('M120 170L640 520L640 190L905 368',N,9)+LN('M100 376H1120',O,6,'stroke-dasharray="20 14"')+LN('M100 520H1120',R,6,'stroke-dasharray="20 14"')+B(100,610,1020,4,'#5b6f84',2)
s+=C(426,376,16,O)+T(664,422,'Commander à 55',33,'#96651a',700,'start')+T(110,572,'Stock de sécurité : 15 pièces',38,R,700,'start')+T(662,180,'Livraison',36,G,700,'start')+LN('M426 640V660H640V640',N,5)+T(533,704,'10 jours de délai',34,N,600)
sch('seuil-reapprovisionnement','Quand recommander ?',s+T(1140,744,'4 ventes par jour. Exemple fictif.',26,'#4b5d74',400,'end'))
# 5a montee
s=''
for i,d in enumerate((0,4,7,10,12,12)):
    x=90+i*178;h=d*34;c=G if d>=10 else O if d>=7 else R;s+=B(x,600-max(h,6),130,max(h,6),c,10)+T(x+65,600-h-20,f'{d} j',42,N,800)+T(x+65,652,f'Mois {i+1}',34,N,600)
s+=LN('M70 260H1140',N,5,'stroke-dasharray="18 14"')+T(80,240,'Seuil : 10 jours facturés',36,N,700,'start')+B(60,600,1080,4,'#5b6f84',2)
sch('embauche-jours-factures','Jours facturés par la nouvelle recrue',s+T(60,722,'Journée vendue 400 € HT, coût du poste 3 200 € par mois. Exemple fictif.',26,'#4b5d74',400,'start'))
# 5b cumul
var=.2;J=[0,4,7,10,12,12];ca=[j*400 for j in J];c1=[];c2=[];a=b2=0
for i,x in enumerate(ca):
    a+=x*(1-var)-3200;c1.append(round(a));b2+=(ca[i-1] if i else 0)-x*var-3200;c2.append(round(b2))
print(c1,c2)
y=lambda v:170+(-v)*.040
s=B(60,168,1080,4,'#5b6f84',2)+T(1140,150,'0 €',30,'#4b5d74',500,'end')+LN(line(c1,130,185,y),O,9)+LN(line(c2,130,185,y),R,9)
for i in range(6):
    X=130+i*185;s+=C(X,y(c1[i]),11,O)+C(X,y(c2[i]),11,R)+T(X,690,f'Mois {i+1}',32,N,600)
m=c2.index(min(c2));s+=T(130+m*185,y(min(c2))+54,'− '+f'{-min(c2):,} €'.replace(',',' '),42,R,800)+T(130+3*185+20,y(c1[3])-34,'− '+f'{-min(c1):,} €'.replace(',',' '),42,'#96651a',800)
s+=B(70,500,32,32,O,8)+T(116,528,'Payé comptant',32,N,600,'start')+B(70,550,32,32,R,8)+T(116,578,'Payé à 30 jours',32,N,600,'start')
sch('embauche-tresorerie','Effet cumulé sur la trésorerie',s+T(60,740,'Coûts variables de 20 % payés le mois même. Hors TVA, exemple fictif.',26,'#4b5d74',400,'start'))