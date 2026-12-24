from h import *
META=dict(file='/tmp/yt/calc/annee.xlsx',tabs=['Annee'],pied='Exemple fictif · montants hors taxes',
sheets={'Annee':dict(mr=10,mc=4,cw=[210,120,120,110],nom='Bilan de l’année',fm={'C8':'=C5*C6-C7'})},
ov={'hook':L('Trente minutes, un café, six chiffres',('Dix minutes pour remplir',''),('Dix minutes pour comprendre',''),('Dix minutes pour décider','')),
'fuite':D('18 000 € de ventes en plus, et pourtant',('La marge gagnée',N,[['En un an','+ 4 500 €']]),('Les charges fixes',R,[['En un an','+ 7 800 €',R]]),('Le résultat',R,[['En un an','− 3 300 €',R]])),
'action':L('Trois phrases pour l’an prochain',('Je continue…','Ce qui a marché cette année'),('J’arrête…','Ce qui a coûté sans rapporter'),('Je commence…','Une seule nouveauté, avec une date')),
'cta':CTA('Prévisionnel Excel offert','Pour préparer vos douze prochains mois','pilotageexcel.fr/decouvrir','Votre phrase « j’arrête… » ?')})
A='1 · Remplir';B='2 · Comprendre';C='3 · Décider'
S=[
("L’année se termine. Vous avez travaillé dur, et vous n’avez pas envie de tableaux compliqués. Donnez-vous trente minutes, un café, et six chiffres. Vous saurez exactement ce que cette année vous a appris.",'',[('','ov','hook'),('trente minutes','it',1),('un café','it',2),('et six','it',3)]),
("Dix minutes pour remplir, dix pour comprendre, dix pour décider. Commençons.",'',[]),
("Voici une entreprise de nettoyage fictive. On note l’an dernier, et cette année. Les ventes d’abord : de 210 000 à 228 000 euros. Le taux de marge : de 63 à 60 %. Les charges fixes : de 117 000 à 124 800 euros.",A,[('','ov',''),('','sheet','Annee'),('','cam','A1:D10')]+[('','type',c+str(k),'') for c in 'BCD' for k in range(5,11)]+[('210 000','type','B5','210 000 €'),('228 000','type','C5','228 000 €'),('63 à','type','B6','63,0 %'),('60 %','type','C6','60,0 %'),('117 000','type','B7','117 000 €'),('124 800','type','C7','124 800 €')]),
("Ensuite, ce qu’il reste : 15 300 euros l’an dernier, 12 000 cette année. L’argent sur le compte : 21 000, puis 15 400 euros. Et le poids du plus gros client : 22 %, puis 31 % des ventes.",A,[('15 300','type','B8','15 300 €'),('12 000','type','C8','12 000 €'),('21 000','type','B9','21 000 €'),('15 400','type','C9','15 400 €'),('22 %','type','B10','22,0 %'),('31 %','type','C10','31,0 %')]),
("Maintenant, l’écart. C’est la colonne qui parle. Les ventes montent de 18 000 euros. Mais le résultat baisse de 3 300 euros.",B,[('l’écart','type','D5','18 000 €'),('l’écart','type','D6','−3,0 %'),('C’est la','type','D7','7 800 €'),('C’est la','type','D8','−3 300 €'),('C’est la','type','D9','−5 600 €'),('C’est la','type','D10','9,0 %'),('Les ventes','hl','D5:D5'),('Mais le','hl','D8:D8')]),
("Pourquoi ? La marge n’a apporté que 4 500 euros de plus, car chaque contrat rapporte moins. Et les charges fixes ont pris 7 800 euros. L’entreprise a travaillé plus, pour gagner moins.",B,[('','ov','fuite'),('La marge','it',1),('Et les charges','it',2),('L’entreprise','it',3)]),
("Il y a une autre alerte, plus discrète. Un seul client représente 31 % des ventes. S’il part, presque un tiers de l’activité part avec lui.",B,[('','ov',''),('','sheet','Annee'),('','cam','A1:D10'),('Un seul','hl','A10:D10')]),
("Dernière étape : décider. Ne faites pas une liste de vingt résolutions. Complétez trois phrases. Je continue. J’arrête. Je commence.",C,[('','ov','action'),('Je continue','it',1),('J’arrête','it',2),('Je commence','it',3)]),
("Notre entreprise de nettoyage pourrait dire : je continue les contrats d’entretien. J’arrête les chantiers à petite marge. Je commence à chercher deux nouveaux clients, avant le 31 mars.",C,[]),
("Écrivez vos trois phrases à côté du tableau, et rouvrez-le dans trois mois. C’est le plus beau cadeau que vous puissiez faire à votre entreprise.",C,[]),
("Pour préparer vos douze prochains mois, le prévisionnel Excel est offert. Le lien est sous la vidéo. Et vous, quelle est votre phrase « j’arrête » ? Dites-le en commentaire. Merci pour cette année, et à bientôt.",'',fin(('Pour préparer','Le lien','Et vous'))),
]
