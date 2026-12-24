from h import *
MO=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']
META=dict(file='/tmp/packs/calc/b3_Commerce.xlsx',tabs=['ATTERRISSAGE'],pied='Pack Entrepreneur Commerce · exemple fictif',
sheets={'ATTERRISSAGE':dict(rows=list(range(3,28)),mc=14,A=300,w=84,fz=1,mrow=1),'SYNTHESE':dict(sheet='ATTERRISSAGE',rows=[29,30,31,32,33,34],mc=4,cw=[330,140,140,140],nom='ATTERRISSAGE')},
ov={'hook':D('Fin d’année : quand l’apprenez-vous ?',('Avec le bilan',R,[['Trois à six mois après','trop tard',R]]),('Avec l’atterrissage',V,[['Deux mois avant','encore le temps',V]])),
'idee':F('L’atterrissage en une ligne','L’année complète, avant la fin de l’année',['10 mois réels','déjà réalisés'],['2 mois prévus','ce qu’il reste à faire',V,'+']),
'courbe':dict(type='courbe',t='Solde du compte en fin de mois',V=[31032,28764,28969,26106,25876,27455,24845,24772,14042,2391,7391,12391],lab=MO,min=0,max=35000,pas=5,seuil=10000,sl='Seuil d’alerte : 10 000 €',sx=2,marks=[[9,'Octobre : 2 391 €',R,'bas'],[11,'Décembre : 12 391 €',V,'haut']]),
'action':L('Deux mois pour corriger',('Un prix ou une portion à revoir','Sur les trois plats les plus vendus'),('Un achat à reporter en janvier','Ce qui n’est pas urgent'),('Une réservation avec acompte','Repas de fin d’année')),
'cta':CTA('Pack Entrepreneur Commerce','Fichier Excel, paiement unique','pilotageexcel.fr','Savez-vous où finira votre année ?')})
A='1 · L’idée';B='2 · Les ventes';C='3 · Le résultat';E='4 · Le compte';G='5 · Corriger'
S=[
("Commerçants, restaurateurs, comment finira votre année ? Si vous attendez le bilan pour le savoir, il sera trop tard pour changer quoi que ce soit.",'',[('','ov','hook'),('Si vous','it',1),('il sera','it',2)]),
("Il existe une méthode simple : l’atterrissage. Comme un pilote, vous regardez où vous allez vous poser, pendant que vous volez encore.",'',[]),
("Le principe tient en une ligne. On prend les mois déjà réalisés. On ajoute les mois qui restent, tels qu’on les prévoit. On obtient l’année complète, avant la fin de l’année.",A,[('','ov','idee'),('On prend','it',1),('On ajoute','it',2),('On obtient','it',3)]),
("Voici un restaurant fictif, fin octobre. La deuxième ligne indique 1 pour un mois réel, 0 pour un mois prévu. Dix mois sont connus. Novembre et décembre viennent du budget.",A,[('','ov',''),('','sheet','ATTERRISSAGE'),('','camx','H3:N8'),('La deuxième','hl','A4:N4'),('Dix mois','hl','H4:K4'),('Novembre','hl','L4:M4')]),
("Regardons les ventes. 40 280 euros en octobre, puis 42 000 euros prévus chaque mois. Total de l’année : 494 233 euros. Le budget prévoyait 504 000. L’écart est faible.",B,[('40 280','hl','K6:K6'),('puis 42 000','hl','L6:M6'),('494 233','hl','N6:N6')]),
("Mais les ventes ne disent pas tout. Voici la synthèse. L’excédent brut, c’est ce que l’activité dégage. Il atteindra 34 142 euros, au lieu de 60 000. C’est 43 % de moins que prévu.",C,[('Voici','sheet','SYNTHESE'),('Voici','cam','A29:D34'),('L’excédent','hl','A33:D33'),('34 142','hl','B33:B33'),('60 000','hl','C33:C33')]),
("D’où vient l’écart ? Des charges : 16 091 euros de plus que prévu. Les ventes, elles, n’expliquent que 9 767 euros. C’est donc sur les achats qu’il faut travailler, pas sur la publicité.",C,[('Des charges','hl','A32:D32'),('Les ventes','hl','A31:D31')]),
("Et le compte bancaire ? En octobre, il est à 2 391 euros, bien en dessous du seuil d’alerte. Si novembre et décembre se passent comme prévu, il remonte à 12 391 euros.",E,[('','ov','courbe'),('En octobre','it',1),('il remonte','it',2)]),
("Attention, ce n’est qu’une prévision. Si les deux mois sont moins bons, le compte restera sous le seuil. C’est justement pour cela qu’il faut agir maintenant.",E,[]),
("Avec deux mois devant vous, vous pouvez encore corriger. Revoyez un prix ou une portion, sur vos plats les plus vendus. Reportez un achat en janvier. Et demandez un acompte pour les repas de fin d’année.",G,[('','ov','action'),('Revoyez','it',1),('Reportez','it',2),('Et demandez','it',3)]),
("L’atterrissage fait partie du pack Entrepreneur Commerce. Le lien est sous la vidéo. Et vous, savez-vous où finira votre année ? Dites-le en commentaire.",'',fin(('L’atterrissage','Le lien','Et vous'))),
]
