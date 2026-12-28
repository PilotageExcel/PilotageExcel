GR='#4b5d74'
eur=lambda v:('− ' if v<0 else '')+f'{abs(v):,}'.replace(',',' ')+' €'
note=lambda t,y=730:T(60,y,t,26,GR,400,'start')
# 1 BFR : l'argent pris dans la glace
s=B(60,590,1080,16,D,8)
s+='<path d="M330 190L420 120H900L810 190Z" fill="#cfe8f4" opacity=".9"/><path d="M810 190L900 120V510L810 590Z" fill="#7fb2cf" opacity=".85"/>'
s+=B(330,190,480,400,'#a9d3e8',0,'opacity=".55"')
s+=''.join(coin(x,y,r) for x,y,r in((410,540,42),(505,546,42),(600,540,42),(695,546,42),(455,462,42),(550,466,42),(650,460,42),(600,384,42)))
s+=B(330,190,480,400,'#d8f0fb',0,'opacity=".28"')+LN('M360 225V350M360 380V410',W,10,'opacity=".8"')+LN('M752 214L790 252M752 262L790 300',W,6,'opacity=".6"')
s+=B(420,232,300,92,D,18)+T(570,296,'26 000 €',52,W,800)
s+=''.join(coin(x,560,28) for x in(130,196))+T(163,500,'Disponible',28,'#cfe0ee',600)+T(1020,360,'Bloqué',34,W,700)+T(1020,402,'entre facture',28,'#cfe0ee',500)+T(1020,438,'et paiement',28,'#cfe0ee',500)
cover('calcul-bfr-services-excel',s)
# 2 balance agee : les factures vieillissent
def fac(x,y,r,c,k=1):return f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{B(-62,-80,124,160,W,8,"stroke=%s#c4d1da%s stroke-width=%s2%s"%((chr(34),)*4))}{B(-46,-62,60,12,c,6)}{B(-46,-34,92,8,"#cbd8de",4)}{B(-46,-14,76,8,"#cbd8de",4)}{B(-46,6,92,8,"#cbd8de",4)}{B(6,36,40,24,c,6)}</g>'
s='';cols=(('À venir',G,2),('1 à 30 j',O,1),('31 à 60 j','#d9782f',2),('+ de 90 j',R,1))
for i,(n,c,k) in enumerate(cols):
    x=195+i*270;s+=B(x-115,90,230,70,c,16)+T(x,138,n,36,W if c!=O else D,700)+B(x-115,540,230,16,'#9fb6c9',6)
    s+=''.join(fac(x+(j*30-15*(k-1)),430-j*78+(k==1)*6,(-5,6)[j] if k>1 else (3,-7,5,-4)[i],c) for j in reversed(range(k)))
s+=LN('M90 610H1090M1066 590L1092 610L1066 630',W,6)
cover('balance-agee-clients-excel',s)
# 3 TJM : calendrier
s=B(110,70,600,530,W,24)+B(110,70,600,96,G,24)+B(110,130,600,36,G,0)+T(410,134,'Un mois de freelance',38,W,700)+''.join(B(x,44,18,60,'#9fb6c9',9) for x in(230,572))
for i in range(5):s+=T(180+i*115,206,'LMMJV'[i],28,GR,600)
vente={0,1,2,5,6,7,8,10,11,12,15,16,17,18}
for d in range(20):
    x=132+(d%5)*115;y=224+(d//5)*90;v=d in vente;s+=B(x,y,96,74,G if v else '#e3eaef',12)
    s+=LN(f'M{x+32} {y+38}L{x+44} {y+51}L{x+66} {y+24}',W,8) if v else B(x+34,y+33,28,8,'#9fb0bd',4)
s+=f'<g transform="translate(925 330) rotate(6)"><path d="M-170-70L-110-130H150Q170-130 170-110V110Q170 130 150 130H-110L-170 70Z" fill="{O}"/>{C(-118,0,17,N)}{T(35,14,"375 €",82,D,800)}{T(35,66,"par jour, HT",32,D,600)}</g>'
s+=T(930,566,'14 jours vendus sur 20',32,'#cfe0ee',600)
cover('calcul-tjm-freelance-excel',s)
# 1a composition du BFR
def bloc(x,t,l,c0):
    s=T(x+250,150,t,38,c0,700);y=640
    for n,v,c,tc in l:
        h=v*.0108;y-=h;z=24 if h<40 else 30;s+=B(x,y,500,h-4,c,6)+T(x+20,y+h/2-2+z*.35,n,z,tc,600,'start')+T(x+480,y+h/2-2+z*.35,eur(v),z,tc,700,'end')
    return s
s=bloc(60,'Ce que vous avancez',(('Factures clients',36000,N,W),('Travaux en cours',4000,O,D)),N)
s+=bloc(640,'Ce que d’autres avancent',(('Fournisseurs',6000,G,W),('TVA et cotisations',5000,'#2f6f93',W),('Acomptes',3000,L,D)),G)
s+=B(640,196,500,274,'#fbeceb',14,f'stroke="{R}" stroke-width="4" stroke-dasharray="14 10"')+T(890,300,'À financer par vous',34,R,600)+T(890,380,'26 000 €',68,R,800)
sch('bfr-composition','40 000 € avancés, 14 000 € couverts',s+B(50,640,1100,4,'#5b6f84',2)+note('Montants TTC, agence fictive.',712))
# 1b leviers
s=''
for i,(n,n2,v,c) in enumerate((('Aujourd’hui','paiement à 45 jours',26000,R),('Paiement à 30 jours','au lieu de 45',14000,O),('Et plus d’acomptes','9 000 € au lieu de 3 000 €',8000,G))):
    x=80+i*370;h=v*.0145;s+=B(x,590-h,300,h,c,12)+T(x+150,590-h-22,eur(v),50,N,800)+T(x+150,640,n,32,N,700)+T(x+150,680,n2,26,GR,500)
sch('bfr-leviers','Le même chiffre d’affaires, trois BFR',s+B(60,590,1080,4,'#5b6f84',2)+note('Agence fictive, 24 000 € TTC facturés par mois.',736))
# 2a tranches
s=''
for i,(n,v,c) in enumerate((('Non échu',8400,G),('1 à 30 jours',2400,O),('31 à 60 jours',7800,'#d9782f'),('61 à 90 jours',0,GR),('Plus de 90 jours',3000,R))):
    y=140+i*106;s+=T(60,y+50,n,34,N,600,'start')+B(390,y,max(v*.066,6),74,c,10)+T(410+max(v*.066,6),y+50,eur(v),38,N,800,'start')
sch('balance-agee-tranches','21 600 € à encaisser, dont 13 200 € en retard',s+note('Situation au 28 décembre 2026, montants TTC. Exemple fictif.',722))
# 2b calendrier de relance
s=''
for i,(a,bb,c) in enumerate((('5 jours avant','Message de rappel, sans reproche',G),('Lendemain','Premier e-mail, facture jointe',O),('8 jours après','Appel : obtenir une date','#d9782f'),('15 jours après','Relance écrite et pénalités',R),('30 jours après','Décider : échéancier ou mise en demeure','#8b241a'))):
    Y=165+i*112;s+=C(95,Y,28,c)+T(95,Y+11,str(i+1),30,W if c!=O else D,800)+(LN(f'M95 {Y+38}V{Y+74}','#9fb6c9',8) if i<4 else '')+T(150,Y+12,a,34,N,800,'start')+T(440,Y+12,bb,32,N,500,'start')
sch('relances-calendrier','Cinq moments pour relancer',s+note('Rythme proposé, à adapter à vos clients et à vos contrats.'))
# 3a jours
s='';st=(('Année',365,365,N,'365'),('Week-ends',365,104,'#9fb0bd','− 104'),('Fériés',261,7,'#9fb0bd','− 7'),('Congés',254,30,O,'− 30'),('Imprévus',224,4,O,'− 4'),('Non vendu',220,66,R,'− 66'),('Vendus',154,154,G,'154'))
for i,(n,top,h,c,l) in enumerate(st):
    x=62+i*156;k=1.18;y=640-top*k;s+=B(x,y,134,max(h*k,6),c,8)+T(x+67,y-16,l,38,N,800)+T(x+67,682,n,26,N,600)
    if i<6:s+=LN(f'M{x+134} {640-(top if i==0 else top-h)*k}H{x+156}','#8aa0b3',3)
sch('tjm-jours-vendus','De 365 jours à 154 jours vendus',s+B(50,640,1100,4,'#5b6f84',2)+note('Congés, imprévus et temps non vendu : hypothèses fictives.',736))
# 3b sensibilite
s=''
for i,(j,c) in enumerate(((100,R),(130,O),(154,G),(180,'#4f8fb8'))):
    v=round(57420/j);h=v*.72;x=90+i*270;s+=B(x,610-h,210,h,c,12)+T(x+105,610-h-20,f'{v} €',50,N,800)+T(x+105,662,f'{j} jours',36,N,700)
sch('tjm-selon-jours','Moins de jours vendus, tarif plus haut',s+B(60,610,1080,4,'#5b6f84',2)+note('57 420 € à couvrir dans l’année. Tarif par jour HT, exemple fictif.',728))
