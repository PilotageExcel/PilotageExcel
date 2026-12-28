# Recalcul de tous les chiffres du lot 2026-12-28 (exemples fictifs)
from datetime import date,timedelta as td
# 1 BFR
v,j,enc,ach,df,ac,dt=24000,45,4000,6000,30,3000,5000
bfr=lambda v,j,ac,k=1:(v*j/30+enc*k-ach*k*df/30-ac-dt*k)
b=bfr(v,j,ac);assert b==26000 and v*j/30==36000 and b/v*30==32.5
assert bfr(v,30,ac)==14000 and bfr(v,30,9000)==8000 and v/30==800
g=bfr(v*1.25,j,ac*1.25,1.25);assert g==32500 and 30000-b==4000 and 30000-g==-2500
assert 20000*1.2==v and 5000*1.2==ach and 4000-1000+2000==dt
# 2 balance agee
J=date(2026,12,28);F=[('A',4800,date(2027,1,15)),('B',3600,date(2027,1,10)),('C',2400,date(2026,12,12)),('A',6000,date(2026,11,18)),('D',1800,date(2026,11,5)),('E',3000,date(2026,9,15))]
R=[max(0,(J-e).days) for _,_,e in F];assert R==[0,0,16,40,53,104],R
tr=lambda r:0 if r==0 else 1 if r<=30 else 2 if r<=60 else 3 if r<=90 else 4
S=[0]*5
for (c,m,e),r in zip(F,R):S[tr(r)]+=m
assert S==[8400,2400,7800,0,3000] and sum(S)==21600 and sum(S[1:])==13200;print('retard',13200/21600,'A',6000/13200)
# 3 TJM
P=date(2027,1,1);N=[P+td(i) for i in range(365)];W=[d for d in N if d.weekday()<5]
paq=date(2027,3,28);fer=[P,paq+td(1),date(2027,5,1),date(2027,5,8),paq+td(39),paq+td(50),date(2027,7,14),date(2027,8,15),date(2027,11,1),date(2027,11,11),date(2027,12,25)]
f=[d for d in fer if d.weekday()<5];assert (len(N)-len(W),len(f))==(104,7);o=len(W)-7;assert o==254
t=o-30-4;assert t==220;fa=round(t*.7);assert fa==154
c=30000+14000+8200;assert c==52200;r=c*1.1;print('TJM',c/fa,r/fa,'faux',c/t,'manque',c-c/t*fa)
for d in(100,130,154,180):print(d,r/d)
print('remise',375*fa,375*fa/337.5, 237*154, 52200-237*154)
