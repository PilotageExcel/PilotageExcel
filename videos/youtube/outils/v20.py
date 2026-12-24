from h import *
MO=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']
META=dict(file='/tmp/packs/calc/b4_Commerce.xlsx',tabs=['HYPOTHESES_VENTES','COUTS_FIXES_VARIABLES','BUDGET_ACTIVITE','TRESO_PREVISIONNELLE'],pied='Pack Entrepreneur Commerce · exemple fictif',
sheets={'HYPOTHESES_VENTES':dict(rows=[1,3,4,5],mc=4,cw=[230,170,190,190],nom='HYPOTHESES'),'COUTS_FIXES_VARIABLES':dict(rows=[1,3,4,5,7,8,9,10,12,13,14],mc=3,cw=[260,190,200],nom='COUTS'),
'BUDGET_ACTIVITE':dict(rows=[1,3,4,7,8,10,11],mc=5,cw=[330,120,120,120,120],nom='BUDGET',txt={'A11':'Excédent brut prévisionnel'}),'TRESO_PREVISIONNELLE':dict(rows=[1,3,4,7,8,9,11,12],mc=5,cw=[330,120,120,120,120],nom='TRESORERIE')},
ov={'hook':L('Quatre décisions pour l’année prochaine',('Vos prix','Les gardez-vous ?'),('Vos volumes','Combien de ventes par mois ?'),('Vos dépenses','Qu’est-ce qui va augmenter ?'),('Votre réserve','Combien au 31 décembre ?')),
'courbe':dict(type='courbe',t='Compte prévu en fin de mois',V=[16750,21100,25450,29800,34150,38500,42850,47200,51550,55900,60250,64600],lab=MO,min=0,max=80000,pas=4,marks=[[0,'Janvier : 16 750 €',N,'haut'],[11,'Décembre : 64 600 €',V,'haut']]),
'manque':L('Ce que ce budget ne compte pas encore',('La TVA à reverser','Elle passe sur votre compte, mais elle n’est pas à vous'),('L’impôt et votre rémunération','Si elle n’est pas dans les salaires'),('Un imprévu','Une panne, un arrêt de travail')),
'test':D('Le test à faire',('Budget de base',V,[['Excédent par mois','5 500 €',V]]),('200 repas de moins',R,[['Excédent par mois','≈ 3 500 €',R]])),
'cta':CTA('Pack Entrepreneur Commerce','Fichier Excel, paiement unique','pilotageexcel.fr','Quand préparez-vous votre budget ?')})
A='1 · Les ventes';B='2 · Les dépenses';C='3 · Le résultat';E='4 · Le compte';G='5 · Le test'
S=[
("Commerçants, restaurateurs, l’année 2028 commence dans dix semaines. C’est maintenant qu’elle se décide, pas en janvier. Il vous faut quatre décisions, et un fichier Excel.",'',[('','ov','hook'),('C’est maintenant','it',1),('pas en','it',2),('Il vous faut','it',3),('et un fichier','it',4)]),
("Notre exemple est un restaurant fictif. Il a fini l’année avec un compte très bas. Cette fois, il veut décider avant.",'',[]),
("Première décision : les ventes. Un repas à 19 euros hors taxes, 1 900 repas par mois. Des boissons à 6 euros, 1 400 par mois. Cela fait 44 500 euros de ventes mensuelles.",A,[('','ov',''),('','sheet','HYPOTHESES_VENTES'),('','cam','A1:D5'),('Un repas','hl','A4:D4'),('Des boissons','hl','A5:D5'),('Cela fait','hl','D4:D5')]),
("Remarquez la méthode : un prix, une quantité. Pas un gros chiffre tombé du ciel. Si vous vous trompez, vous saurez lequel des deux corriger.",A,[('un prix','hl','B4:B5'),('une quantité','hl','C4:C5')]),
("Deuxième décision : les dépenses. Les achats, qui suivent les ventes : 21 400 euros. Le loyer, les salaires, l’énergie, qui ne bougent pas : 17 600 euros. Demandez dès maintenant les nouveaux tarifs à vos fournisseurs.",B,[('','sheet','COUTS_FIXES_VARIABLES'),('','cam','A1:C14'),('Les achats','hl','A4:C5'),('Le loyer','hl','A7:C14')]),
("Excel fait la soustraction. 44 500 euros de ventes, moins 39 000 euros de charges. Il reste 5 500 euros par mois, avant l’impôt et le remboursement du prêt.",C,[('','sheet','BUDGET_ACTIVITE'),('','cam','A1:E11'),('44 500','hl','A4:E4'),('moins','hl','A10:E10'),('Il reste','hl','A11:E11')]),
("Troisième étape, souvent oubliée : le compte en banque. Il part de 12 400 euros. Chaque mois, le prêt prend 1 150 euros. Il reste donc 4 350 euros de plus sur le compte.",E,[('','sheet','TRESO_PREVISIONNELLE'),('','cam','A1:E12'),('Il part','hl','B4:B4'),('Chaque mois','hl','A9:E9'),('Il reste','hl','A11:E11')]),
("Sur le papier, le compte monte à 64 600 euros en décembre. C’est beau. C’est même trop beau.",E,[('','ov','courbe'),('Sur le','it',1),('en décembre','it',2)]),
("Car il manque des choses. La TVA à reverser. L’impôt, et peut-être votre rémunération. Et un imprévu, parce qu’il y en a toujours un. Ajoutez-les avant de faire des projets.",E,[('','ov','manque'),('La TVA','it',1),('L’impôt','it',2),('Et un imprévu','it',3)]),
("Dernière étape : le test. Et s’il y avait 200 repas de moins chaque mois ? L’excédent passe de 5 500 à environ 3 500 euros. Le restaurant tient. Mais il sait qu’il ne peut pas perdre beaucoup plus.",G,[('','ov','test'),('Et s’il','it',1),('L’excédent','it',2)]),
("Le pack Entrepreneur Commerce contient tous ces onglets. Le lien est sous la vidéo. Et vous, quand préparez-vous votre budget : en octobre, en janvier, ou jamais ? Dites-le en commentaire.",'',fin(('Le pack','Le lien','Et vous'))),
]
