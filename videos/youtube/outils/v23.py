from h import *
META=dict(file='/tmp/yt/calc/bord.xlsx',tabs=['Tableau'],pied='Exemple fictif · montants hors taxes',
sheets={'Tableau':dict(mr=10,mc=5,cw=[180,115,110,110,125],nom='Tableau de bord',fm={'E5':'=SI(B5>=C5;"OK";"À regarder")','E7':'=SI(B7<=C7;"OK";"À regarder")'})},
ov={'hook':D('Deux tableaux de bord',('Trente chiffres',R,[['On le regarde','une fois',R]]),('Six chiffres',V,[['On le regarde','chaque mois',V]])),
'six':L('Six chiffres, trois questions',('Est-ce que je gagne de l’argent ?','Ventes, taux de marge, charges fixes'),('Est-ce que je peux payer ?','Compte bancaire, factures en retard'),('Et demain ?','Commandes à venir')),
'action':L('Le rendez-vous du cinq du mois',('Remplir les six chiffres','Dix minutes'),('Regarder seulement les alertes','Laissez le reste'),('Choisir une action, une seule','Avec un nom et une date')),
'cta':CTA('Formation Tableau de bord','Construire le vôtre, en vidéos courtes','pilotageexcel.fr/formations','Quel est votre chiffre numéro un ?')})
A='1 · Je gagne ?';B='2 · Je peux payer ?';C='3 · Et demain ?';E='4 · Les couleurs'
D0=[('','type',c+str(k),'') for c in 'BCE' for k in range(5,11)]
S=[
("Vous avez déjà essayé de faire un tableau de bord. Trente chiffres, des graphiques, des couleurs. Et vous l’avez regardé une seule fois ? C’est normal. Il vous en faut six.",'',[('','ov','hook'),('Trente','it',1),('Il vous','it',2)]),
("Six chiffres, qui répondent à trois questions. Est-ce que je gagne de l’argent ? Est-ce que je peux payer ? Et demain ?",'',[('','ov','six'),('Est-ce que je gagne','it',1),('Est-ce que je peux','it',2),('Et demain','it',3)]),
("Voici un atelier de décoration fictif. Une ligne par chiffre. À côté, un repère : ce que l’on veut atteindre, ou ne pas dépasser.",A,[('','ov',''),('','sheet','Tableau'),('','cam','A1:E10'),('Une ligne','hl','A5:A10'),('un repère','hl','C4:D4')]+D0),
("Un : les ventes du mois. 38 000 euros, pour un objectif de 40 000. Deux : le taux de marge. 62 %, au lieu de 65. Trois : les charges fixes. 17 800 euros, pour un maximum de 17 500.",A,[('38 000','type','B5','38 000 €'),('40 000','type','C5','40 000 €'),('62 %','type','B6','62,0 %'),('65','type','C6','65,0 %'),('17 800','type','B7','17 800 €'),('17 500','type','C7','17 500 €')]),
("Quatre : l’argent sur le compte. 14 500 euros, pour un minimum de 12 000. Cinq : les factures en retard. 2 300 euros, alors que l’on accepte 1 500 au plus.",B,[('14 500','type','B8','14 500 €'),('12 000','type','C8','12 000 €'),('2 300','type','B9','2 300 €'),('1 500','type','C9','1 500 €')]),
("Six, le chiffre que tout le monde oublie : les commandes à venir. 45 000 euros sont déjà signés, pour un objectif de 40 000. C’est le seul des six qui parle de l’avenir.",C,[('45 000','type','B10','45 000 €'),('40 000','type','C10','40 000 €')]),
("Reste à faire parler le tableau. Une petite formule compare le chiffre et le repère. Elle écrit OK, ou bien, à regarder.",E,[('Une petite','type','E5','À regarder'),('Une petite','type','E6','À regarder'),('Elle écrit','type','E7','À regarder'),('Elle écrit','type','E8','OK'),('ou bien','type','E9','À regarder'),('ou bien','type','E10','OK')]),
("Ici, quatre lignes sont à regarder. Faut-il tout corriger ? Non. Cherchez celle qui explique les autres. La marge a baissé, et les ventes aussi. Le compte tient encore, et les commandes sont bonnes. La priorité, c’est donc le taux de marge.",E,[('Ici','hl','E5:E7'),('La marge','hl','A6:E6'),('Le compte','hl','A8:E8'),('et les commandes','hl','A10:E10'),('La priorité','hl','A6:E6')]),
("Fixez un rendez-vous, le cinq de chaque mois. Remplissez les six chiffres. Regardez seulement les alertes. Et choisissez une action, une seule, avec un nom et une date.",'5 · Le rendez-vous',[('','ov','action'),('Remplissez','it',1),('Regardez','it',2),('Et choisissez','it',3)]),
("Dans trois mois, vous aurez trois colonnes. Dans un an, douze. Vous verrez alors ce qu’aucun chiffre seul ne montre : la direction.",'5 · Le rendez-vous',[]),
("La formation Tableau de bord vous aide à construire le vôtre. Le lien est sous la vidéo. Et vous, quel chiffre regardez-vous en premier ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
