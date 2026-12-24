import sys,types
src=open('/tmp/yt/classeurs.py').read().split("cl('marge'")[0];exec(src)
P=lambda x:(x,PC)
cl('seuil',{'Seuil':('Le seuil de rentabilité','Salon de coiffure, montants hors taxes. Exemple fictif.',['Par mois','Aujourd’hui','Loyer en hausse','Prix à 48 €'],[['Charges fixes',9000,10800,9000],['Prix moyen par client',45,45,48],['Coût par client',9,9,9],['Marge par client','=B6-B7','=C6-C7','=D6-D7',{'bg':V}],['Clients à servir',('=ROUNDUP(B5/B8,0)','0'),('=ROUNDUP(C5/C8,0)','0'),('=ROUNDUP(D5/D8,0)','0'),{'b':1,'bg':V}],['Jours d’ouverture',(22,'0'),(22,'0'),(22,'0')],['Clients par jour',('=ROUNDUP(B9/B10,0)','0'),('=ROUNDUP(C9/C10,0)','0'),('=ROUNDUP(D9/D10,0)','0'),{'b':1,'bg':V}]],[30,18,20,18])})
def cr(c):return None
lig=[['Chiffre d’affaires',170000,180000],['− Achats et sous-traitance',64600,72000],['Marge','=B5-B6','=C5-C6',{'b':1,'bg':V}],['− Charges fixes',86000,90000],['Excédent brut','=B7-B8','=C7-C8',{'b':1,'bg':V}],['− Amortissements',6000,6000],['Résultat d’exploitation','=B9-B10','=C9-C10',{'b':1,'bg':V}],['− Intérêts d’emprunt',1400,2000],['− Impôt (25 %)','=(B11-B12)*0.25','=(C11-C12)*0.25'],['Résultat net','=B11-B12-B13','=C11-C12-C13',{'b':1,'bg':V}],['Marge ÷ chiffre d’affaires',P('=B7/B5'),P('=C7/C5')]]
for r,l in enumerate(lig,5):l.insert(3,P(f'=C{r}-B{r}') if r==15 else f'=C{r}-B{r}')
cl('compte',{'Compte':('Le compte de résultat en cinq lignes','Atelier de menuiserie, montants hors taxes. Exemple fictif.',['En euros','L’an dernier','Cette année','Écart'],lig,[34,18,18,18])})
