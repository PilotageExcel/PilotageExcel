from h import *
META=dict(file='/tmp/yt/calc/stock.xlsx',tabs=['Stocks'],pied='Exemple fictif · montants hors taxes',
sheets={'Stocks':dict(mr=9,mc=5,cw=[125,160,115,130,115],fm={'D5':'=B5/C5','E5':'=360/D5','D8':'=B8/C8','E8':'=360/D8'})},
ov={'hook':D('Deux façons de garder 15 000 €',('Sur le compte',V,[['Vous pouvez','payer, investir']]),('Sur les étagères',R,[['Vous pouvez','attendre',R]])),
'rot':F('La rotation, pour une famille de produits','12 fois par an : le rayon se renouvelle chaque mois',['24 000 €','achats vendus en un an'],['2 000 €','stock moyen',V,'÷']),
'gain':D('La vaisselle, deux situations',('Aujourd’hui',R,[['Jours en rayon','240'],['Argent bloqué','6 000 €',R]]),('Objectif',V,[['Jours en rayon','120'],['Argent bloqué','3 000 €',V]])),
'action':L('Trois gestes simples',('Arrêtez de recommander ce qui dort','Même en promotion fournisseur'),('Regroupez en lots','Une tasse avec un paquet de thé'),('Fixez un maximum par famille','Écrit sur le bon de commande')),
'cta':CTA('Formation Stocks','Mesurer et alléger son stock, en vidéos courtes','pilotageexcel.fr/formations','Quel produit dort chez vous ?')})
A='1 · Le calcul';B='2 · Les jours';C='3 · Le produit qui dort';E='4 · L’action'
Q=[('','type',c+str(r),'') for r in range(5,10) for c in 'DE']
S=[
("Commerçants, regardez vos étagères. Ce ne sont pas des produits. C’est de l’argent. Et une partie de cet argent dort peut-être depuis huit mois.",'',[('','ov','hook'),('regardez','it',1),('Et une partie','it',2)]),
("Dans cette vidéo, on cherche quel produit dort, et combien il vous coûte. Un seul calcul suffit : la rotation des stocks.",'',[]),
("Voici une boutique de thé fictive. Quatre familles de produits. Pour chacune, on note deux chiffres. Ce que l’on a vendu dans l’année, au prix d’achat. Et la valeur moyenne du stock.",A,[('','ov',''),('','sheet','Stocks'),('','cam','A1:E9'),('Quatre','hl','A5:A8'),('Ce que','hl','B5:B8'),('Et la valeur','hl','C5:C8')]+Q),
("Prenons les thés. 24 000 euros vendus dans l’année, pour 2 000 euros de stock. 24 000 divisé par 2 000, cela fait 12. Le stock se renouvelle 12 fois par an.",A,[('','ov','rot'),('24 000','it',1),('2 000','it',2),('cela fait','it',3)]),
("Une rotation, ce n’est pas facile à imaginer. Transformons-la en jours : 360 divisé par 12. Un paquet de thé reste 30 jours en rayon.",B,[('','ov',''),('','sheet','Stocks'),('','cam','A1:E9'),('','hl','A5:C5'),('','type','D5','12,0'),('Un paquet','type','E5','30')]),
("Même chose pour le café : 30 jours. Les coffrets : 120 jours. C’est plus long, mais ils se vendent surtout à Noël.",B,[('Même','type','D6','12,0'),('30 jours','type','E6','30'),('Les coffrets','type','D7','3,0'),('120','type','E7','120')]),
("Et la vaisselle ? 9 000 euros vendus, pour 6 000 euros de stock. Une rotation de 1,5. Chaque tasse attend 240 jours. Huit mois.",C,[('Et la','hl','A8:C8'),('Une rotation','type','D8','1,5'),('240','type','E8','240')]),
("La vaisselle fait 11 % des ventes, mais 40 % du stock. Voilà le produit qui dort. Sans ce tableau, personne ne l’aurait vu, car le rayon est joli et bien rempli.",C,[('11 %','hl','B8:B8'),('40 %','hl','C8:C8')]),
("Que gagne-t-on à agir ? Si la vaisselle tourne deux fois plus vite, le stock passe de 6 000 à 3 000 euros. 3 000 euros reviennent sur le compte. Avec les mêmes ventes.",E,[('','ov','gain'),('Que','it',1),('le stock','it',2)]),
("Comment faire ? Arrêtez de recommander ce qui dort, même avec une remise. Regroupez en lots : une tasse avec un paquet de thé. Et fixez un maximum par famille, écrit sur le bon de commande.",E,[('','ov','action'),('Arrêtez','it',1),('Regroupez','it',2),('Et fixez','it',3)]),
("Faites ce tableau une fois par trimestre. Commencez par vos quatre plus grosses familles. Cela prend une demi-heure, et vous saurez où regarder.",'À vous',[]),
("La formation Stocks détaille la méthode, avec des exemples. Le lien est sous la vidéo. Et chez vous, quel produit dort depuis trop longtemps ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et chez'))),
]
