from h import *
META=dict(file='/tmp/yt/calc/retard.xlsx',tabs=['Relances'],pied='Exemple fictif · montants TTC',
sheets={'Relances':dict(mr=11,mc=5,cw=[150,110,120,130,90],fm={'D5':'=B5*C5','D9':'=B9*C9','E9':'=RANG(D9;D5:D10)'})},
ov={'hook':D('Deux façons de relancer',('Au hasard',R,[['On appelle','le plus gentil']]),('Avec un ordre',V,[['On appelle','le plus risqué',V]])),
'deux':L('Une facture devient risquée quand',('Le montant est élevé','Elle pèse sur votre compte'),('Le retard est long','Plus on attend, moins on est payé'),('Les deux à la fois','C’est elle qu’il faut appeler')),
'part':D('Total dû : 13 550 €',('Moins de 45 jours',N,[['Trois factures','6 900 €']]),('45 jours et plus',R,[['Trois factures','6 650 €',R]])),
'msg':L('Trois messages, trois tons',('Avant l’échéance : le rappel','« Votre facture arrive à échéance lundi. »'),('Dès le retard : l’appel','« Y a-t-il un problème avec la facture ? »'),('Après 30 jours : l’écrit','Une date limite, et les pénalités prévues')),
'avant':L('Pour avoir moins de retards',('Facturez le jour même','Pas à la fin du mois'),('Demandez un acompte','Surtout au premier contrat'),('Notez le nom de la personne qui paie','Ce n’est pas toujours votre contact')),
'cta':CTA('Formation Facturation et relances','Se faire payer à temps, en vidéos courtes','pilotageexcel.fr/formations','Quel est votre plus long retard ?')})
A='1 · La liste';B='2 · Le calcul';C='3 · L’ordre';E='4 · Le message'
Q=[('','type',c+str(r),'') for r in range(5,11) for c in 'DE']
VD={5:'57 600',6:'48 750',7:'108 000',8:'9 600',9:'223 200',10:'27 000'}
S=[
("Vous avez plusieurs factures en retard, et une heure devant vous pour relancer. Vous commencez par qui ? Souvent, on appelle le client le plus sympathique. C’est rarement le bon.",'',[('','ov','hook'),('Souvent','it',1),('C’est rarement','it',2)]),
("On va faire un tableau de six lignes, qui vous donne l’ordre des appels. Il prend cinq minutes.",'',[]),
("Voici une petite entreprise fictive, début août. Six clients sont en retard. On note le montant de la facture, et le nombre de jours de retard. Au total, 13 550 euros manquent sur le compte.",A,[('','ov',''),('','sheet','Relances'),('','cam','A1:E11'),('Six clients','hl','A5:A10'),('le montant','hl','B5:B10'),('et le nombre','hl','C5:C10'),('13 550','hl','B11:B11')]+Q),
("Qui appeler en premier ? L’Atelier Marin doit le plus : 4 800 euros. Le Café du Port attend depuis le plus longtemps : 75 jours. Les deux semblent urgents. Et pourtant, ce n’est aucun des deux.",A,[('L’Atelier','hl','A5:C5'),('Le Café','hl','A6:C6')]),
("Une facture est risquée quand le montant est élevé, et quand le retard est long. Il faut regarder les deux à la fois.",B,[('','ov','deux'),('le montant','it',1),('et quand','it',2),('Il faut','it',3)]),
("Alors on multiplie le montant par les jours de retard. Pour l’Atelier Marin : 4 800 fois 12, soit 57 600. Ce chiffre n’est pas de l’argent. C’est une note de priorité.",B,[('','ov',''),('','sheet','Relances'),('','cam','A1:E11'),('4 800','hl','B5:C5'),('57 600','type','D5','57 600')]),
("On recopie la formule pour tous les clients. La note la plus haute est celle du Garage Petit : 3 600 euros, 62 jours de retard. C’est lui qu’il faut appeler ce matin.",B,[('On recopie','type','D'+str(r),VD[r]) for r in (6,7,8,10)]+[('On recopie','type','D9','223 200'),('Garage','hl','A9:D9'),('C’est lui','type','E9','1')]),
("Ensuite la Mairie, puis l’Atelier, puis le Café. Le Studio Nova, avec 8 jours de retard, recevra un simple message. Vous savez maintenant comment utiliser votre heure.",C,[('la Mairie','type','E7','2'),('puis l’Atelier','type','E5','3'),('puis le Café','type','E6','4'),('Le Studio','type','E10','5'),('Le Studio','type','E8','6')]),
("Autre information utile : trois factures ont 45 jours de retard ou plus. Elles font 6 650 euros, la moitié du total. Trois appels suffisent donc à récupérer la moitié de l’argent.",C,[('','ov','part'),('Autre','it',1),('Elles font','it',2)]),
("Adaptez le ton. Avant l’échéance, un rappel aimable. Dès le retard, un appel, pour savoir s’il y a un problème. Après 30 jours, un écrit, avec une date limite et les pénalités prévues au contrat.",E,[('','ov','msg'),('Avant','it',1),('Dès','it',2),('Après','it',3)]),
("Et pour avoir moins de retards : facturez le jour même, demandez un acompte, et notez le nom de la personne qui paie vraiment.",'5 · Prévenir',[('','ov','avant'),('facturez','it',1),('demandez','it',2),('et notez','it',3)]),
("La formation Facturation et relances vous donne la méthode complète. Le lien est sous la vidéo. Et vous, quel est votre plus long retard de paiement ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
