from h import *
M=dict(mr=44,mc=14,A=350,w=88,fz=1,mrow=3)
META=dict(file='/tmp/packs/calc/p1_Commerce.xlsx',tabs=['RESULTAT','TRESORERIE','TABLEAU DE BORD'],pied='Pack Essentiel Commerce · exemple fictif',
sheets={'RESULTAT':M,'TRESORERIE':dict(mr=33,mc=14,A=330,w=88,fz=1,mrow=4),'TABLEAU DE BORD':dict(mr=16,mc=6,A=330,w=150)},
ov={'hook':D('Le même restaurant, trois mois plus tard',('Juillet',V,[['Ventes HT','49 461 €'],['Solde du compte','24 845 €',V]]),('Octobre',R,[['Ventes HT','40 280 €'],['Solde du compte','2 391 €',R]])),
'plan':L('L’enquête en trois étapes',('Le compte','À quel moment il se vide'),('La cause','Quelle dépense a grossi'),('L’action','Ce que vous changez cette semaine')),
'part':D('Sur 100 € encaissés, payés aux fournisseurs',('Janvier',V,[['15 701 ÷ 35 535','44 €',V]]),('Octobre',R,[['31 923 ÷ 40 418','79 €',R]])),
'action':L('Trois actions à lancer',('Comparez vos cinq plus gros achats','Facture de janvier, facture d’octobre'),('Répartissez les échéances fournisseurs','Pas tout le même mois'),('Suivez le compte chaque semaine','Avec un seuil d’alerte')),
'cta':CTA('Pack Essentiel Commerce','Fichier Excel, paiement unique','pilotageexcel.fr','Quel achat a le plus augmenté chez vous ?')})
A='1 · Le compte';B='2 · La cause';C='3 · L’action'
S=[
("Restaurateurs, vous avez servi beaucoup de clients cet été, et à l’automne, votre compte est presque vide ? Cherchons où est passé l’argent.",'',[('','ov','hook'),('vous avez','it',1),('à l’automne','it',2)]),
("Voici un restaurant fictif. En juillet, il vend pour 49 461 euros, son record de l’année. Fin octobre, il lui reste 2 391 euros en banque.",'',[]),
("On va suivre l’argent en trois étapes : le compte, la cause, puis l’action.",'',[('','ov','plan'),('le compte','it',1),('la cause','it',2),('puis l’action','it',3)]),
("Première étape, l’onglet Trésorerie. Regardez la ligne du bas : le solde en fin de mois. Jusqu’en août, tout va bien. Le compte tourne autour de 25 000 euros.",A,[('','ov',''),('','sheet','TRESORERIE'),('','cam','A1:N20'),('Regardez','camx','E26:K33'),('le solde','hl','E31:K31'),('Jusqu’en août','hl','I31:I31')]),
("En septembre, il tombe à 14 042 euros. En octobre, à 2 391 euros. Le seuil d’alerte était à 10 000.",A,[('En septembre','hl','J31:J31'),('En octobre','hl','K31:K31'),('Le seuil','hl','K32:K33')]),
("Est-ce que les clients ont disparu ? Non. En octobre, il encaisse 40 418 euros, plus qu’en janvier. Le problème n’est pas l’argent qui entre.",A,[('En octobre','hl','K28:K28'),('Le problème','hl','')]),
("Deuxième étape : l’argent qui sort. Le loyer ne bouge pas. Les salaires, presque pas. Mais regardez les fournisseurs : 15 701 euros en janvier, 33 173 euros en septembre.",B,[('','camx','B13:K25'),('Le loyer','hl','A14:K14'),('Les salaires','hl','A15:K15'),('les fournisseurs','hl','A13:K13'),('15 701','hl','B13:B13'),('33 173','hl','J13:J13')]),
("En janvier, sur 100 euros encaissés, 44 partaient chez les fournisseurs. En octobre, 79. Voilà où est passé l’argent.",B,[('','ov','part'),('En janvier','it',1),('En octobre','it',2)]),
("L’onglet Résultat le confirme. Le taux de marge passe de 54,4 % en janvier à 40,1 % en octobre. Chaque plat vendu rapporte un peu moins, mois après mois.",B,[('','ov',''),('','sheet','RESULTAT'),('','camx','B9:K16'),('Le taux','hl','A16:K16'),('54,4','hl','B16:B16'),('40,1','hl','K16:K16'),('Chaque plat','hl','A16:K16')]),
("Et l’été a caché le problème. Il y avait tant de ventes que le compte tenait. Quand les ventes baissent, les factures de l’été, elles, arrivent.",B,[('Il y avait','hl','A9:K9'),('Quand','hl','J9:K9')]),
("Troisième étape : l’action. Prenez vos cinq plus gros achats, et comparez les factures de janvier et d’octobre. Répartissez les échéances de vos fournisseurs. Et regardez votre compte chaque semaine.",C,[('','ov','action'),('Prenez','it',1),('Répartissez','it',2),('Et regardez','it',3)]),
("Le pack Essentiel Commerce contient ces tableaux. Vous collez vos ventes et votre relevé bancaire, et vous lisez la réponse. Le lien est sous la vidéo. Et chez vous, quel achat a le plus augmenté ? Dites-le en commentaire.",'',fin(('Vous collez','Le lien','Et chez vous'))),
]
