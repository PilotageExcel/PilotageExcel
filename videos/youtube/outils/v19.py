from h import *
META=dict(file='/tmp/yt/calc/investir.xlsx',tabs=['Four'],pied='Exemple fictif · montants hors taxes',
sheets={'Four':dict(mr=11,mc=3,cw=[250,130,130],nom='Four',fm={'B7':'=B5+B6','B9':'=B8/B7','B11':'=B7-B10'})},
ov={'hook':D('Un four neuf à 24 000 €',('Le vendeur dit',V,[['« Il se paie','tout seul »']]),('Vous demandez',N,[['En combien','d’années ?']])),
'q':L('Trois calculs avant de signer',('Le gain','Ce que l’achat rapporte ou fait économiser'),('La durée','Combien d’années pour le rembourser'),('L’annuité','Est-ce que le gain paie le prêt ?')),
'duel':D('Il reste chaque année, prêt payé',('Version prévue',V,[['6 000 − 5 300','+ 700 €',V]]),('Version prudente',R,[['4 000 − 5 300','− 1 300 €',R]])),
'opt':L('Trois autres chemins',('Attendre six mois','Et mettre de côté une partie du prix'),('Acheter d’occasion','Avec une garantie écrite'),('Négocier la durée du prêt','Une annuité plus basse, mais plus d’intérêts')),
'cta':CTA('Formation Investissement','Décider avec des chiffres, en vidéos courtes','pilotageexcel.fr/formations','Quel achat hésitez-vous à faire ?')})
A='1 · Le gain';B='2 · La durée';C='3 · Le prêt';E='4 · La version prudente'
S=[
("Un vendeur vous propose une machine neuve. 24 000 euros. Il vous dit qu’elle se paie toute seule. Peut-être. Mais en combien d’années ? Faisons le calcul avant de signer.",'',[('','ov','hook'),('Il vous dit','it',1),('Mais en','it',2)]),
("Trois calculs suffisent. Le gain. La durée pour rembourser l’achat. Et l’annuité du prêt.",'',[('','ov','q'),('Le gain','it',1),('La durée','it',2),('Et l’annuité','it',3)]),
("Voici une boulangerie fictive, qui veut changer son four. Que va-t-il apporter ? D’abord, des ventes en plus. Mais attention : on compte la marge, pas les ventes. 4 200 euros par an.",A,[('Que va','ov',''),('Que va','sheet','Four'),('Que va','cam','A1:C11')]+[('Que va','type',c+str(k),'') for c in 'BC' for k in range(5,12)]+[('4 200','type','B5','4 200 €')]),
("Ensuite, une économie d’énergie : 1 800 euros par an. Le four rapporte donc 6 000 euros chaque année.",A,[('1 800','type','B6','1 800 €'),('6 000','type','B7','6 000 €')]),
("Deuxième calcul : la durée. 24 000 divisé par 6 000. Il faut 4 ans pour rembourser le four. Il doit durer au moins huit ans. Jusqu’ici, le vendeur a raison.",B,[('24 000','type','B8','24 000 €'),('4 ans','type','B9','4,0')]),
("Troisième calcul : le prêt. La banque demande 5 300 euros par an, pendant 5 ans. Le four en rapporte 6 000. Il reste 700 euros par an. C’est serré, mais cela passe.",C,[('5 300','type','B10','5 300 €'),('700','type','B11','700 €')]),
("Maintenant, soyez prudent. Et si le four rapportait un tiers de moins ? 2 800 euros de marge, et 1 200 euros d’énergie. Le gain tombe à 4 000 euros.",E,[('2 800','type','C5','2 800 €'),('1 200','type','C6','1 200 €'),('4 000','type','C7','4 000 €')]),
("Il faut alors 6 ans, au lieu de 4. Et surtout, le gain ne paie plus le prêt.",E,[('6 ans','type','C8','24 000 €'),('6 ans','type','C9','6,0'),('Et surtout','type','C10','5 300 €'),('ne paie','type','C11','−1 300 €')]),
("Dans cette version, il manque 1 300 euros par an. Est-ce que la boulangerie peut les sortir de sa trésorerie, pendant cinq ans ? Si oui, elle peut signer. Si non, elle doit attendre.",E,[('','ov','duel'),('','it',1),('il manque','it',2)]),
("Entre signer et renoncer, il y a d’autres chemins. Attendre six mois, en mettant de côté. Acheter d’occasion, avec une garantie. Ou négocier un prêt plus long, en sachant qu’il coûtera plus d’intérêts.",'5 · Décider',[('','ov','opt'),('Attendre','it',1),('Acheter','it',2),('Ou négocier','it',3)]),
("Retenez la règle : si le projet tient dans la version prudente, c’est un bon projet. S’il ne tient que dans la version du vendeur, prenez le temps.",'5 · Décider',[]),
("La formation Investissement reprend ces calculs, étape par étape. Le lien est sous la vidéo. Et vous, quel achat hésitez-vous à faire ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
