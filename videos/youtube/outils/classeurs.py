import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
N='14305A';J='FFF2CC';V='E8F4EE';S=Side(style='thin',color='B9C6D6');BD=Border(left=S,right=S,top=S,bottom=S)
EU='#,##0 "€"';PC='0.0%'
def cl(nom,feuilles):
    w=openpyxl.Workbook();w.remove(w.active)
    for t,(titre,note,ent,lignes,larg) in feuilles.items():
        s=w.create_sheet(t);s['A1']=titre;s['A1'].font=Font(name='Arial',size=15,bold=True,color=N);s['A2']=note;s['A2'].font=Font(name='Arial',size=10,italic=True,color='5D6B7C')
        for i,x in enumerate(ent,1):
            c=s.cell(4,i,x);c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor=N);c.alignment=Alignment(horizontal='left' if i==1 else 'center');c.border=BD
        for r,l in enumerate(lignes,5):
            st=l[-1] if isinstance(l[-1],dict) else {};l=[x for x in l if not isinstance(x,dict)]
            for i,x in enumerate(l,1):
                c=s.cell(r,i);f=None
                if isinstance(x,tuple):x,f=x
                c.value=x;c.border=BD;c.number_format=f or EU;num=not(isinstance(x,str) and not x.startswith('='))
                sai=num and not(isinstance(x,str));c.font=Font(name='Arial',size=10,bold=bool(st.get('b')) or i==1,color='0000FF' if sai else '222222')
                if sai:c.fill=PatternFill('solid',fgColor=J)
                elif st.get('bg'):c.fill=PatternFill('solid',fgColor=st['bg'])
                c.alignment=Alignment(horizontal='left' if i==1 or not num else 'right')
        for i,x in enumerate(larg):s.column_dimensions['ABCDEFGHIJKLMN'[i]].width=x
    w.save(nom+'.xlsx')
P=lambda x:(x,PC)
cl('marge',{'Marges':('Marge, taux de marge, taux de marque','Montants hors taxes. Exemple fictif.',['Produit','Coût d’achat','Prix de vente','Marge','Taux de marge','Taux de marque'],[[n,a,b,f'=C{r}-B{r}',P(f'=D{r}/B{r}'),P(f'=D{r}/C{r}')] for r,(n,a,b) in enumerate((('Lampe',60,100),('Coussin',12,30),('Table',240,336)),5)],[26,18,18,16,18,18]),
'Prix juste':('Trouver le prix à partir du taux visé','Prix = coût ÷ (1 − taux de marque visé). Exemple fictif.',['Produit','Coût d’achat','Taux de marque visé','Prix juste','Prix avec × 1,40','Écart par vente'],[['Table',240,P(.4),'=B5/(1-C5)','=B5*1.4','=D5-E5'],['Lampe',60,P(.4),'=B6/(1-C6)','=B6*1.4','=D6-E6'],['Coussin',12,P(.4),'=B7/(1-C7)',('=B7*1.4','#,##0.0 "€"'),('=D7-E7','#,##0.0 "€"')]],[26,18,24,18,20,20])})
m=['Mois 1','Mois 2','Mois 3','Mois 4']
def tre(enc):return [['Solde de départ',8000]+[f'={c}8' for c in 'BCD'],['+ Encaissé']+enc,['− Payé']+[7000]*4,['Solde de fin']+[f'={c}5+{c}6-{c}7' for c in 'BCDE']+[{'b':1,'bg':V}]]
cl('tresorerie',{'Resultat':('Le résultat','Ce que l’agence gagne. Hors taxes, exemple fictif.',['Agence de communication']+m+['Total'],[['Factures envoyées']+[10000]*4+['=SUM(B5:E5)'],['Charges']+[7000]*4+['=SUM(B6:E6)'],['Résultat']+[f'={c}5-{c}6' for c in 'BCDEF']+[{'b':1,'bg':V}]],[32,16,16,16,16,16]),
'Tresorerie':('La trésorerie, clients à 60 jours','Ce qui bouge sur le compte.',['Agence de communication']+m,tre([0,0,10000,10000]),[32,18,18,18,18]),
'Avec acompte':('La trésorerie, avec 30 % d’acompte','Même prix, mêmes charges.',['Agence de communication']+m,tre([3000,3000,10000,10000]),[32,18,18,18,18])})
