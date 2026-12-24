from h import *
META=dict(file='/tmp/yt/calc/prix.xlsx',tabs=['Prix'],pied='Exemple fictif · montants hors taxes',
sheets={'Prix':dict(mr=14,mc=3,cw=[230,115,330],fm={'B7':'=B5+B6','B9':'=B7/B8','B12':'=B10+B11','B14':'=B12/(1-B13)'})},
ov={'hook':D('Une mission de trois jours',('Prix au feeling',R,[['Comme la concurrence','900 €',R]]),('Prix calculé',V,[['Pour vivre de son travail','?',V]])),
'jours':D('Une année de travail',('Jours travaillés',N,[['Environ','218 jours']]),('Jours facturés',R,[['Dans cet exemple','120 jours',R]])),
'ou':L('Où passent les autres jours ?',('Les devis et les rendez-vous',''),('La comptabilité et les relances',''),('La prospection et la formation','')),
'marche':L('Et si le marché est moins cher ?',('Réduisez le contenu, pas le prix','Moins de retouches, moins de livrables'),('Gagnez du temps','Un modèle, une méthode'),('Refusez certaines missions','Une mission à perte prend la place d’une bonne')),
'cta':CTA('Formation Prix','Fixer un prix juste, en vidéos courtes','pilotageexcel.fr/formations','Combien de jours facturez-vous par an ?')})
A='1 · Le total à couvrir';B='2 · Les jours facturés';C='3 · La mission';E='4 · Le prix'
S=[
("Indépendants, un client vous demande un devis pour trois jours de travail. Vous regardez la concurrence, et vous répondez 900 euros. Est-ce que vous gagnez votre vie avec ce prix ? Faisons le calcul.",'',[('','ov','hook'),('et vous répondez','it',1),('Est-ce','it',2)]),
("Notre exemple : une graphiste indépendante, fictive. Première question : combien faut-il gagner dans l’année ? Elle veut 36 000 euros, cotisations comprises.",A,[('Première','ov',''),('Première','sheet','Prix'),('Première','cam','A1:C14')]+[('Première','type','B'+str(k),'') for k in range(6,15)]+[('36 000','type','B5','36 000 €')]),
("Elle ajoute ses charges fixes : le loyer du bureau, les logiciels, l’assurance, le comptable. 12 000 euros. Total à couvrir : 48 000 euros.",A,[('12 000','type','B6','12 000 €'),('48 000','type','B7','48 000 €')]),
("Deuxième question, la plus importante : combien de jours allez-vous vraiment facturer ? Une année compte environ 218 jours travaillés. Mais elle n’en facture que 120.",B,[('','ov','jours'),('218','it',1),('120','it',2)]),
("Où passent les autres ? Dans les devis et les rendez-vous. Dans la comptabilité et les relances. Dans la prospection. Ce sont des jours de travail, mais aucun client ne les paie.",B,[('','ov','ou'),('Dans les devis','it',1),('Dans la comptabilité','it',2),('Dans la prospection','it',3)]),
("48 000 divisé par 120 : une journée lui coûte 400 euros. Si elle avait divisé par 218, elle aurait trouvé 220 euros. Et elle aurait travaillé à perte toute l’année.",B,[('','ov',''),('','sheet','Prix'),('','cam','A1:C14'),('120','type','B8','120'),('400','type','B9','400 €')]),
("Troisième étape : la mission. Trois jours à 400 euros, cela fait 1 200 euros. Elle doit aussi acheter des photos, pour 200 euros. La mission lui coûte donc 1 400 euros.",C,[('1 200','type','B10','1 200 €'),('200 euros. La','type','B11','200 €'),('1 400','type','B12','1 400 €')]),
("Dernière étape : une marge de sécurité. 10 %, pour les retouches et les retards. On divise 1 400 par 0,90. Le prix à proposer est de 1 556 euros.",E,[('10 %','type','B13','10,0 %'),('1 556','type','B14','1 556 €')]),
("À 900 euros, elle aurait perdu 500 euros sur cette mission. Et plus elle aurait signé de contrats comme celui-là, plus elle aurait perdu.",E,[('À 900','hl','B12:B12'),('Et plus','hl','B14:B14')]),
("Et si le marché est moins cher ? Réduisez le contenu, pas le prix. Gagnez du temps avec une méthode. Ou refusez, car une mission à perte prend la place d’une bonne.",'5 · Négocier',[('','ov','marche'),('Réduisez','it',1),('Gagnez','it',2),('Ou refusez','it',3)]),
("La formation Prix reprend ce calcul étape par étape. Le lien est sous la vidéo. Et vous, combien de jours facturez-vous vraiment par an ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
