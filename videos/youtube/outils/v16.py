from h import *
META=dict(file='/tmp/packs/calc/b3_services.xlsx',tabs=['PLAN_ACTIONS'],pied='Pack Entrepreneur Services · exemple fictif',
sheets={'PLAN_ACTIONS':dict(rows=[3,4,5,6],cols=['B','C','D','E','F','H'],cw=[215,190,220,105,100,135],txt={'H4':'1 200 €','H5':'3 000 €','H6':'1 900 €'},nom='PLAN D’ACTIONS')},
ov={'hook':L('La liste de la rentrée',('Revoir les prix',''),('Relancer les clients',''),('Trouver des missions',''),('Et en décembre ?','La même liste')),
'manque':D('Une idée ou une action ?',('Une idée',R,[['On écrit','« Revoir les prix »']]),('Une action',V,[['On écrit','qui, quoi, quand']])),
'regle':L('Les trois règles',('Trois actions, pas plus','Au-delà, aucune n’avance'),('Un seul responsable par action','Deux responsables, c’est personne'),('Une date de moins de 90 jours','Sinon, c’est un projet')),
'point':L('Le point du vendredi, dix minutes',('Quelle action a avancé ?',''),('Laquelle est bloquée, et pourquoi ?',''),('Le chiffre a-t-il bougé ?','')),
'cta':CTA('Pack Entrepreneur Services','Fichier Excel, paiement unique','pilotageexcel.fr','Quelle est votre première action de rentrée ?')})
A='1 · Le problème';B='2 · L’action';C='3 · Le suivi'
S=[
("Dirigeants, c’est bientôt la rentrée. Vous avez une liste d’idées : revoir les prix, relancer les clients, trouver des missions. Et en décembre, ce sera la même liste ? Voici comment l’éviter.",'',[('','ov','hook'),('revoir','it',1),('relancer','it',2),('trouver','it',3),('Et en décembre','it',4)]),
("La différence tient à peu de chose. Une idée dit : revoir les prix. Une action dit qui fait quoi, et pour quand.",'',[('','ov','manque'),('Une idée','it',1),('Une action','it',2)]),
("Voici le plan d’une société de conseil fictive. Une ligne par action. On commence toujours par le chiffre qui pose problème. Ici, un taux de marge tombé à 48 %.",A,[('','ov',''),('','sheet','PLAN_ACTIONS'),('','cam','B3:H6'),('Une ligne','hl','B4:H6'),('On commence','cam','B3:D6'),('On commence','hl','B3:B3'),('Ici','hl','B4:B4')]),
("Ensuite, la cause. Pas le problème, la cause. La sous-traitance coûte trop cher. Si vous sautez cette colonne, vous risquez de soigner le mauvais mal.",A,[('la cause','hl','C3:C3'),('La sous','hl','C4:C4')]),
("Puis l’action. Elle commence par un verbe, et on doit pouvoir la cocher. Revoir le prix de deux missions. Pas améliorer la rentabilité, car personne ne sait quand c’est fini.",B,[('l’action','hl','D3:D3'),('Revoir le','hl','D4:D4')]),
("Il faut un responsable, un seul. Et une date. Ici, le dirigeant a deux semaines.",B,[('','cam','D3:H6'),('un responsable','hl','E4:E4'),('Et une date','hl','F4:F4')]),
("Dernière colonne : l’impact attendu, en euros. 1 200 euros pour les prix. 3 000 euros pour l’acompte. 1 900 euros pour le forfait annuel. Ce sont des estimations, mais elles vous disent par quoi commencer.",B,[('l’impact','hl','H3:H3'),('1 200','hl','H4:H4'),('3 000','hl','H5:H5'),('1 900','hl','H6:H6')]),
("Retenez trois règles. Trois actions, pas plus : au-delà, aucune n’avance. Un seul responsable par action. Et une date à moins de 90 jours.",B,[('','ov','regle'),('Trois actions','it',1),('Un seul','it',2),('Et une date','it',3)]),
("Un plan ne sert à rien si personne ne le rouvre. Bloquez dix minutes chaque vendredi. Quelle action a avancé ? Laquelle est bloquée ? Et surtout, le chiffre a-t-il bougé ?",C,[('','ov','point'),('Quelle','it',1),('Laquelle','it',2),('Et surtout','it',3)]),
("Quand une action est terminée, notez l’impact constaté à côté de l’impact attendu. Même s’il est décevant. C’est comme cela que vous saurez, l’an prochain, ce qui marche vraiment chez vous.",C,[('','ov',''),('','sheet','PLAN_ACTIONS'),('','cam','D3:H6'),('notez','hl','H4:H6'),('C’est comme','hl','')]),
("Ce plan d’actions fait partie du pack Entrepreneur Services, avec les tableaux qui vous donnent les chiffres de départ. Le lien est sous la vidéo. Et vous, quelle est votre première action de rentrée ? Dites-le en commentaire.",'',fin(('Ce plan','Le lien','Et vous'))),
]
