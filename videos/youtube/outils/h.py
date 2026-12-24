V='#0f7b55';R='#b5382a';N='#14305a'
def L(t,*i):return dict(type='liste',t=t,items=[[x,''] if isinstance(x,str) else list(x) for x in i])
def D(t,*c,note=None):
    d=dict(type='duel',t=t,items=[dict(t=a,c=k,l=[list(z) for z in l]) for a,k,l in c])
    if note:d['note']=note
    return d
def F(t,r,*i):return dict(type='formule',t=t,r=r,items=[list(x) for x in i])
def CTA(t,s,url,q):return dict(type='cta',t=t,s=s,url=url,q=q)
def fin(a):return [('','ov','cta'),(a[0],'it',1),(a[1],'it',2),(a[2],'it',3)]
