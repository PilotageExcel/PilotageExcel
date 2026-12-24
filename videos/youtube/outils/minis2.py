import sys;sys.path[:0]=['/tmp/tuto','/tmp/yt']
from mini import mini
R='#b5382a';V='#0f7b55';N='#14305a'
def duo(a,b,ka,c,d,kc,t):
    f=lambda x,l,v,k:f'<rect x="{x}" y="70" width="215" height="300" rx="20" fill="{k}"/><text x="{x+107}" y="150" font-size="{min(34,round(205/(len(l)*.6)))}" font-weight="700" fill="#fff" text-anchor="middle">{l}</text><text x="{x+107}" y="265" font-size="{min(66,round(200/(len(v)*.62)))}" font-weight="800" fill="#fff" text-anchor="middle">{v}</text>'
    return f'<svg style="position:absolute;left:740px;top:170px;font-family:Poppins" width="490" height="400"><rect width="490" height="400" rx="26" fill="#fff"/><text x="245" y="48" font-size="{min(30,round(460/(len(t)*.6)))}" font-weight="700" fill="#14305a" text-anchor="middle">{t}</text>{f(20,a,b,ka)}{f(255,c,d,kc)}</svg>'
M={
'2027-02-A':('v03','restaurant-plein-compte-vide','Resto plein,','compte vide','Pack Essentiel Commerce',('Juillet','24 845 €',V,'Octobre','2 391 €',R,'Solde du compte')),
'2027-02-B':('v04','classer-releve-bancaire','Relevé','classé seul','Pack Essentiel Services',('À la main','161 lignes',R,'Avec Excel','3 gestes',V,'Votre relevé bancaire')),
'2027-03-A':('v05','seuil-de-rentabilite','Combien de','clients/jour ?','Seuil de rentabilité',('Servis','10',R,'Il en faut','12',V,'Clients par jour')),
'2027-03-B':('v06','prevu-reel','Prévu, réel :','où ça coince ?','Pack Performance Services',('Prévu','69 €',V,'Réel','60 €',R,'Gardé sur 100 € vendus')),
'2027-04-A':('v07','compte-de-resultat','Vos comptes','en 5 lignes','Compte de résultat',('Ventes','+10 000 €',V,'Résultat','−1 500 €',R,'Sur un an')),
'2027-04-B':('v08','cout-matiere','Coût matière :','ça dérive','Pack Performance Commerce',('Janvier','31 %',V,'Octobre','41 %',R,'Coût matière')),
'2027-05-A':('v09','budget-previsionnel','Votre budget','en 4 étapes','Budget sur Excel',('T1','−100 €',R,'T4','9 350 €',V,'Résultat prévu')),
'2027-05-B':('v10','trois-scenarios','Et si… ?','3 scénarios','Pack Entrepreneur Services',('Prudent','13 256 €',R,'Ambitieux','22 262 €',V,'Excédent de l’année')),
'2027-06-A':('v11','bfr','Plus de ventes,','moins d’argent','Le BFR expliqué',('Ventes','+30 %',V,'À avancer','+8 400 €',R,'Le piège de la croissance')),
'2027-06-B':('v12','prix-prestation','Votre prix','est trop bas ?','Calcul sur Excel',('Au feeling','900 €',R,'Calculé','1 556 €',V,'Mission de 3 jours')),
'2027-07-A':('v13','rotation-stocks','L’argent','qui dort','Rotation des stocks',('Thé','30 jours',V,'Vaisselle','240 jours',R,'Temps en rayon')),
'2027-07-B':('v14','atterrissage','Où finira','votre année ?','Pack Entrepreneur Commerce',('Budget','60 000 €',N,'Prévu','34 142 €',R,'Excédent de l’année')),
'2027-08-A':('v15','factures-en-retard','Qui relancer','en premier ?','Factures en retard',('3 appels','6 650 €',V,'Total dû','13 550 €',N,'La moitié en 3 appels')),
'2027-08-B':('v16','plan-d-action','Rentrée :','3 actions','Pack Entrepreneur Services',('Une idée','un jour',R,'Une action','une date',V,'La différence')),
'2027-09-A':('v17','embaucher','Embaucher :','le vrai coût','Calcul sur Excel',('Salaire','2 100 €',N,'Coût réel','2 800 €',R,'Par mois')),
'2027-09-B':('v18','cinq-ratios','5 ratios','à surveiller','Pack Entrepreneur Services',('Marge','60 %',V,'Sécurité','7 %',R,'La même entreprise')),
'2027-10-A':('v19','investir-ou-attendre','Investir','ou attendre ?','Calcul sur Excel',('Prévu','+700 €',V,'Prudent','−1 300 €',R,'Ce qu’il reste par an')),
'2027-10-B':('v20','budget-2028','Votre budget','2028','Pack Entrepreneur Commerce',('Prévu','5 500 €',V,'Test','3 500 €',R,'Excédent par mois')),
'2027-11-A':('v21','prix-clients-panier','Vendre plus :','quel levier ?','Prix, clients ou panier',('Prix +5 %','+1 500 €',V,'Clients +5 %','+750 €',N,'Résultat par mois')),
'2027-11-B':('v22','remise-10','10 % de remise :','ça coûte cher','Pack Performance Commerce',('Prix','−10 %',N,'Marge','−25 %',R,'Ce que vous perdez')),
'2027-12-A':('v23','tableau-de-bord','6 chiffres,','c’est tout','Tableau de bord',('30 chiffres','jamais lu',R,'6 chiffres','chaque mois',V,'Votre tableau de bord')),
'2027-12-B':('v24','bilan-annee','Votre année','en 30 minutes','Fichier Excel gratuit',('Ventes','+18 000 €',V,'Résultat','−3 300 €',R,'Le bilan de l’année')),
}
if __name__=='__main__':
    for k,(m,s,a,b,c,d) in M.items():mini(f'/home/claude/pilotageexcel/videos/youtube/YT-{k}.jpg',a,b,c,duo(*d))
