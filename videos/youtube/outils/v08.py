from h import *
MO=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.']
VT=[35391,32580,37427,39756,40625,46920,49461,48679,39114,40280];MP=[10985,10469,12431,13630,14369,17107,18578,18809,15544,16430]
META=dict(file='/tmp/packs/calc/p2_Commerce.xlsx',tabs=['MARGES','SUIVI_CHARGES'],pied='Pack Performance Commerce · exemple fictif',
sheets={'MARGES':dict(rows=[1,3,4,5,6,8,9],mc=11,A=200,w=76),'SUIVI_CHARGES':dict(rows=[1,3,4,5,7,8,9,10,12,13,14,16],cols=['A','B','E','H'],cw=[230,120,130,150])},
ov={'hook':dict(type='courbe',t='Coût matière, en % des ventes',V=[round(a/b*100,1) for a,b in zip(MP,VT)],lab=MO,min=25,max=45,pas=4,u='%',c=R,marks=[[0,'31,0 %',V,'haut'],[9,'40,8 %',R,'haut']]),
'plan':L('Trois questions',('De combien le coût a-t-il dérivé ?','Mois par mois'),('Combien cela coûte-t-il ?','En euros, pas en pourcentage'),('Où agir en premier ?','Prix, portions ou pertes')),
'calc':F('Ce que coûte la dérive en octobre','Environ 3 900 € de marge en moins, en un mois',['40,8 % − 31,0 %','9,8 points',R],['40 280 €','ventes d’octobre',N,'×']),
'cause':L('Trois causes possibles',('Le prix','Votre fournisseur a augmenté'),('Les portions','L’assiette est plus généreuse qu’avant'),('Les pertes','Ce qui part à la poubelle')),
'action':L('Cette semaine',('Comparez une facture de janvier et une d’octobre','Sur vos cinq plus gros achats'),('Pesez dix assiettes','Et comparez à la recette'),('Notez les pertes pendant sept jours','Une feuille près de la poubelle suffit')),
'cta':CTA('Pack Performance Commerce','Fichier Excel, paiement unique','pilotageexcel.fr','Prix, portions ou pertes ?')})
A='1 · La dérive';B='2 · Le coût';C='3 · La cause'
S=[
("Restaurateurs, votre coût matière augmente d’un point ce mois-ci. Un point, ce n’est rien ? Regardez ce que cela donne après dix mois.",'',[('','ov','hook'),('Un point','it',1),('Regardez','it',2)]),
("Dans cet exemple fictif, le coût matière était de 31 % en janvier. Il est de 40,8 % en octobre. Aucun mois n’a déclenché l’alerte, car chaque hausse était petite.",'',[]),
("On va répondre à trois questions : de combien le coût a dérivé, combien cela coûte, et où agir en premier.",'',[('','ov','plan'),('de combien','it',1),('combien cela','it',2),('et où','it',3)]),
("Ouvrons l’onglet Marges. Le coût matière, c’est la ligne Matières premières, divisée par le chiffre d’affaires. En janvier, 10 985 divisé par 35 391. Cela fait 31 %.",A,[('','ov',''),('','sheet','MARGES'),('','cam','A1:K9'),('c’est la ligne','hl','A6:K6'),('divisée','hl','A4:K4'),('10 985','hl','B6:B6'),('35 391','hl','B4:B4')]),
("En octobre, 16 430 divisé par 40 280. Presque 41 %. Les ventes ont augmenté de 14 %. Les matières premières, de 50 %.",A,[('16 430','hl','K6:K6'),('40 280','hl','K4:K4'),('Les ventes','hl','A4:K4'),('Les matières','hl','A6:K6')]),
("La dernière ligne montre le résultat. Le taux de marge passe de 54,4 % à 40,1 %, sans jamais remonter.",A,[('Le taux','hl','A9:K9'),('54,4','hl','B9:B9'),('40,1','hl','K9:K9')]),
("Combien cela coûte ? Presque 10 points de dérive, sur 40 280 euros de ventes. Cela fait environ 3 900 euros de marge en moins. En un seul mois.",B,[('','ov','calc'),('Presque','it',1),('sur 40 280','it',2),('Cela fait','it',3)]),
("Est-ce vraiment là qu’il faut agir ? L’onglet Suivi des charges classe tout par poids. Les matières premières prennent 36 % des ventes. C’est la première dépense, avant les salaires.",'2 · Le poids',[('','ov',''),('','sheet','SUIVI_CHARGES'),('','cam','A1:H16'),('par poids','hl','H4:H14'),('Les matières','hl','A5:H5'),('avant les','hl','A13:H13')]),
("Reste à trouver la cause. Il n’y en a que trois. Le prix : votre fournisseur a augmenté. Les portions : l’assiette est plus remplie qu’avant. Ou les pertes : ce que vous jetez.",C,[('','ov','cause'),('Le prix','it',1),('Les portions','it',2),('Ou les pertes','it',3)]),
("Pour savoir, faites trois contrôles cette semaine. Comparez une facture de janvier avec une facture récente. Pesez dix assiettes. Et notez ce que vous jetez pendant sept jours.",'4 · L’action',[('','ov','action'),('Comparez','it',1),('Pesez','it',2),('Et notez','it',3)]),
("Le bon réflexe, c’est de regarder ce chiffre chaque mois. À 32 %, vous corrigez une recette. À 41 %, vous cherchez de l’argent.",'4 · L’action',[]),
("Le pack Performance Commerce suit vos marges et vos charges mois par mois. Le lien est sous la vidéo. Et chez vous, c’est plutôt le prix, les portions ou les pertes ? Dites-le en commentaire.",'',fin(('Le pack','Le lien','Et chez'))),
]
