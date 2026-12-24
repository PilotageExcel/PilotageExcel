from h import *
Q=dict(A=330,w=88,fz=1)
META=dict(file='/tmp/packs/calc/b2_services.xlsx',tabs=['HYPOTHESES_VENTES','COUTS_FIXES_VARIABLES','ECARTS_PERFORMANCE'],pied='Pack Performance Services · exemple fictif',
sheets={'HYPOTHESES_VENTES':dict(mr=7,mc=4,cw=[230,170,190,190],rows=[1,3,4,5,6],nom='HYPOTHESES'),'COUTS_FIXES_VARIABLES':dict(rows=[1,3,4,5,6,7,8,9,10,12,13],mc=3,cw=[260,190,200],nom='COUTS'),
'ECARTS_PERFORMANCE':dict(mr=28,mc=14,mrow=3,nom='ECARTS',**Q)},
ov={'hook':D('Fin octobre, après dix mois',('Ventes prévues',N,[['En dix mois','240 000 €']]),('Ventes réelles',R,[['En dix mois','216 901 €',R]])),
'plan':L('Quatre lignes à comparer',('Les ventes','Avez-vous vendu autant que prévu ?'),('La marge','Chaque mission a-t-elle rapporté autant ?'),('Les charges fixes','Ont-elles dépassé ?'),('Le résultat','La somme des trois')),
'cause':D('D’où vient l’écart de 37 353 € ?',('Marge',R,[['35 783 €','96 %',R]]),('Charges fixes',V,[['1 570 €','4 %',V]])),
'marge':D('Ce qui reste sur 100 € vendus',('Prévu',V,[['Après les coûts des missions','69 €',V]]),('Réel',R,[['Après les coûts des missions','60 €',R]])),
'action':L('Un écart, une décision',('Fêtez les bons mois, mais cherchez la cause',''),('Choisissez une seule ligne à corriger','Ici, la marge des missions'),('Regardez l’écart le mois suivant','Le cinq de chaque mois, par exemple')),
'cta':CTA('Pack Performance Services','Fichier Excel, paiement unique','pilotageexcel.fr','Comparez-vous le prévu et le réel ?')})
A='1 · Le prévu';B='2 · Les ventes';C='3 · La marge';E='4 · Les charges'
S=[
("Prestataires de services, en janvier vous vous êtes fixé un objectif de ventes. À quand remonte la dernière fois où vous l’avez regardé ?",'',[('','ov','hook'),('un objectif','it',1),('À quand','it',2)]),
("Voici une société de conseil fictive. Elle prévoyait 240 000 euros en dix mois. Elle a fait 216 901 euros. Il manque 23 099 euros. Mais ce n’est pas le vrai problème, et nous allons voir pourquoi.",'',[]),
("Pour comprendre, on compare quatre lignes : les ventes, la marge, les charges fixes, et le résultat.",'',[('','ov','plan'),('les ventes','it',1),('la marge','it',2),('les charges fixes','it',3),('et le résultat','it',4)]),
("D’abord, le prévu. On note les prestations, leur prix, et la quantité par mois. Trois missions à 3 500 euros, trois forfaits à 1 900, trois formations à 2 600. Cela fait 24 000 euros par mois.",A,[('','ov',''),('','sheet','HYPOTHESES_VENTES'),('','cam','A1:D6'),('leur prix','hl','B3:B6'),('la quantité','hl','C3:C6'),('Trois missions','hl','A4:D4'),('trois forfaits','hl','A5:D5'),('trois formations','hl','A6:D6'),('Cela fait','hl','D4:D6')]),
("Puis les coûts prévus : ce qui dépend des missions, et ce qui ne bouge pas.",A,[('','sheet','COUTS_FIXES_VARIABLES'),('','cam','A1:C13'),('ce qui dépend','hl','A4:C6'),('et ce qui ne','hl','A7:C13')]),
("Le réel, lui, vient de vos ventes et de vos charges. Regardez la première ligne d’écart. En juillet, il manque 12 718 euros. En septembre, 8 632 euros de plus que prévu.",B,[('','sheet','ECARTS_PERFORMANCE'),('','camx','E6:K16'),('Regardez','hl','A9:K9'),('En juillet','hl','H9:H9'),('En septembre','hl','J9:J9')]),
("Septembre était donc un très bon mois ? Descendez d’une ligne. La marge, elle, dépasse à peine l’objectif : 179 euros de plus.",C,[('Descendez','hl','A15:K15'),('179','hl','J15:J15')]),
("8 632 euros de ventes en plus, et presque rien en marge. Les missions ont coûté trop cher à produire.",C,[('8 632','hl','J9:J9'),('et presque','hl','J15:J15')]),
("Voilà le vrai problème. L’entreprise prévoyait de garder 69 euros sur 100 euros vendus. Elle n’en garde que 60.",C,[('','ov','marge'),('L’entreprise','it',1),('Elle n’en','it',2)]),
("Et les charges fixes ? 157 euros d’écart par mois. Ce n’est pas là qu’il faut chercher.",E,[('','ov',''),('','sheet','ECARTS_PERFORMANCE'),('','camx','E18:K28'),('157','hl','A21:K21')]),
("Au total, il manque 37 353 euros de résultat. La marge en explique 96 %. Les charges fixes, 4 %. Vous savez maintenant où agir.",E,[('','ov','cause'),('La marge','it',1),('Les charges','it',2)]),
("Un écart ne sert à rien sans décision. Cherchez la cause, même dans un bon mois. Choisissez une seule ligne à corriger. Et regardez l’écart le mois suivant.",'5 · Décider',[('','ov','action'),('Cherchez','it',1),('Choisissez','it',2),('Et regardez','it',3)]),
("Ces tableaux sont dans le pack Performance Services. Le lien est sous la vidéo. Et vous, comparez-vous le prévu et le réel chaque mois ? Dites-le en commentaire.",'',fin(('Ces tableaux','Le lien','Et vous'))),
]
