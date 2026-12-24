from h import *
META=dict(file='/tmp/yt/calc/bfr.xlsx',tabs=['BFR'],pied='Exemple fictif · montants TTC',
sheets={'BFR':dict(mr=9,mc=4,cw=[250,115,115,130],fm={'B8':'=B5+B6-B7'})},
ov={'hook':D('Une bonne nouvelle qui coûte cher',('Commandes',V,[['Cette année','+ 30 %',V]]),('Compte bancaire',R,[['En fin de mois','vide',R]])),
'temps':L('L’histoire d’une cuisine sur mesure',('Jour 1 : vous achetez le bois','L’argent sort'),('Jour 30 : vous posez la cuisine','Vous envoyez la facture'),('Jour 75 : le client paie','L’argent rentre enfin')),
'form':F('Le besoin en fonds de roulement','28 000 € à avancer en permanence',['12 000 €','stocks'],['30 000 €','factures clients',N,'+'],['14 000 €','factures fournisseurs',V,'−']),
'levier':L('Trois leviers pour avancer moins d’argent',('Moins de stock','Commander plus souvent, en plus petite quantité'),('Des clients qui paient plus tôt','Acompte, facture envoyée le jour même'),('Un délai fournisseur','Négocié avant la commande')),
'cta':CTA('Formations PilotageExcel','Trésorerie, marges, BFR, en vidéos courtes','pilotageexcel.fr/formations','Quel est votre délai de paiement moyen ?')})
A='1 · L’idée';B='2 · Le calcul';C='3 · Quand on grandit';E='4 · La solution'
S=[
("Vous avez 30 % de commandes en plus, et votre compte se vide ? Ce n’est pas une erreur de gestion. C’est votre BFR. Trois lettres qui font tomber des entreprises en pleine croissance.",'',[('','ov','hook'),('Vous avez','it',1),('et votre compte','it',2)]),
("BFR veut dire besoin en fonds de roulement. Oubliez le nom. Retenez l’idée : c’est l’argent que vous avancez, avant d’être payé.",A,[]),
("Prenons un menuisier fictif. Le premier jour, il achète le bois. Un mois plus tard, il pose la cuisine, et il envoie la facture. Le client paie 45 jours après. Pendant tout ce temps, le menuisier avance l’argent.",A,[('','ov','temps'),('Le premier','it',1),('Un mois','it',2),('Le client','it',3)]),
("Le calcul se fait en trois lignes. Un : les stocks. Le bois et les pièces qui attendent dans l’atelier. 12 000 euros.",B,[('','ov',''),('','sheet','BFR'),('','cam','A1:D9')]+[('','type',k,'') for k in ('B6','B7','B8','C5','C6','C7','C8','C9','D5','D6','D7','D8','D9')]+[('12 000','type','B5','12 000 €')]),
("Deux : les factures envoyées, mais pas encore payées par les clients. 30 000 euros. Trois : à l’inverse, les factures de vos fournisseurs que vous n’avez pas encore réglées. 14 000 euros. Celles-là vous aident.",B,[('30 000','type','B6','30 000 €'),('14 000','type','B7','14 000 €')]),
("On additionne les deux premières, on retire la troisième. Il reste 28 000 euros. C’est l’argent bloqué en permanence dans l’activité.",B,[('','ov','form'),('On additionne','it',1),('les deux','it',2),('on retire','it',3),('28 000','it',4)]),
("Maintenant, les ventes augmentent de 30 %. Bonne nouvelle ? Les stocks augmentent aussi. Les factures clients aussi. Le BFR passe à 36 400 euros.",C,[('','ov',''),('','sheet','BFR'),('','cam','A1:D9'),('Les stocks','type','C5','15 600 €'),('Les factures','type','C6','39 000 €'),('aussi. Le BFR','type','C7','18 200 €'),('36 400','type','C8','36 400 €')]),
("Il faut trouver 8 400 euros de plus. Avant même d’avoir encaissé la première commande supplémentaire. Voilà pourquoi une entreprise qui grandit peut manquer d’argent.",C,[('8 400','type','C9','8 400 €')]),
("Que se passe-t-il si les clients paient à 30 jours, au lieu de 45 ? Les factures en attente descendent à 20 000 euros. Le BFR tombe à 18 000. 10 000 euros reviennent sur le compte. Sans emprunt.",E,[('Que se','type','D5','12 000 €'),('20 000','type','D6','20 000 €'),('20 000','type','D7','14 000 €'),('18 000','type','D8','18 000 €'),('10 000 euros','type','D9','−10 000 €')]),
("Vous avez donc trois leviers. Moins de stock. Des clients qui paient plus tôt, avec un acompte. Et un délai négocié avec vos fournisseurs. Choisissez-en un, et recalculez votre BFR dans un mois.",E,[('','ov','levier'),('Moins de','it',1),('Des clients','it',2),('Et un délai','it',3)]),
("Nos formations expliquent ces calculs avec des exemples simples. Le lien est sous la vidéo. Et vous, au bout de combien de jours vos clients paient-ils ? Dites-le en commentaire.",'',fin(('Nos formations','Le lien','Et vous'))),
]
