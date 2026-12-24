from h import *
META=dict(file='/tmp/yt/calc/seuil.xlsx',tabs=['Seuil'],pied='Exemple fictif · montants hors taxes',
sheets={'Seuil':dict(mr=11,mc=4,cw=[190,120,130,120],keep=0,nom='Seuil',fm={'B8':'=B6-B7','B9':'=ARRONDI.SUP(B5/B8;0)','B11':'=ARRONDI.SUP(B9/B10;0)'})},
ov={'hook':D('La même journée, deux lectures',('Ce que vous voyez',N,[['Clients servis','10']]),('Ce qu’il faut savoir',R,[['Clients nécessaires','?',R]])),
'plan':L('Trois chiffres suffisent',('Vos charges fixes','Ce que vous payez même sans client'),('Votre marge par client','Prix moyen moins coût direct'),('Votre objectif du jour','Un nombre de clients')),
'fixe':D('Deux sortes de charges',('Fixes',N,[['Même sans client','Loyer, salaires']]),('Variables',V,[['À chaque client','Produits, fournitures']])),
'form':F('Le seuil de rentabilité','250 clients par mois',['9 000 €','charges fixes'],['36 €','marge par client',V,'÷']),
'levier':D('Trois situations, trois objectifs',('Aujourd’hui',N,[['Clients par jour','12']]),('Loyer en hausse',R,[['Clients par jour','14',R]]),('Prix à 48 €',V,[['Clients par jour','11',V]])),
'action':L('À faire aujourd’hui',('Additionnez vos charges fixes du mois',),('Calculez votre marge par client',),('Notez l’objectif près de la caisse',)),
'cta':CTA('Formation Rentabilité','Seuil, marge de sécurité, objectifs, en vidéos courtes','pilotageexcel.fr/formations','Combien de clients par jour vous faut-il ?')})
META['ov']['action']['items']=[[x[0],''] for x in META['ov']['action']['items']]
A='1 · Les charges fixes';B='2 · La marge par client';C='3 · L’objectif'
S=[
("Vous tenez un salon, un commerce ou un restaurant. Aujourd’hui, vous avez servi 10 clients. Est-ce une bonne journée ? Sans votre seuil de rentabilité, impossible de le dire.",'',[('','ov','hook'),('Aujourd’hui','it',1),('Est-ce','it',2)]),
("Dans cette vidéo, on calcule combien de clients il vous faut chaque jour pour ne pas perdre d’argent. Il suffit de trois chiffres : vos charges fixes, votre marge par client, et vos jours d’ouverture.",'',[('Il suffit','ov','plan'),('vos charges fixes','it',1),('votre marge','it',2),('et vos jours','it',3)]),
("Prenons un salon de coiffure fictif. Premier chiffre : les charges fixes. Le loyer, les salaires, l’assurance. Tout ce qu’il faut payer, même si personne n’entre.",A,[('Premier chiffre','ov','fixe'),('Le loyer','it',1)]),
("Les produits, eux, sont une charge variable. Pas de client, pas de shampoing utilisé.",A,[('Les produits','it',2)]),
("Dans Excel, on note 9 000 euros de charges fixes par mois.",A,[('','ov',''),('','sheet','Seuil'),('','cam','A1:D11')]+[('',"type",k,'') for k in ('B6','B7','B8','B9','B10','B11','C5','C6','C7','C8','C9','C10','C11','D5','D6','D7','D8','D9','D10','D11')]+[('9 000','type','B5','9 000 €')]),
("Deuxième chiffre : la marge par client. Un client paie en moyenne 45 euros. Il coûte 9 euros de produits. Il reste donc 36 euros.",B,[('45','type','B6','45 €'),('9 euros','type','B7','9 €'),('36','type','B8','36 €')]),
("Ces 36 euros servent à payer les charges fixes. 9 000 divisé par 36 : il faut 250 clients par mois. C’est le seuil de rentabilité.",C,[('','ov','form'),('9 000','it',1),('36 : il','it',2),('250','it',3)]),
("Mais 250 clients par mois, cela ne parle à personne. Le salon ouvre 22 jours. 250 divisé par 22 : il faut 12 clients par jour.",C,[('','ov',''),('','type','B9','250'),('22 jours','type','B10','22'),('12 clients','type','B11','12')]),
("Avec 10 clients, la journée n’était donc pas suffisante. Au douzième client, l’équipe a couvert ses charges. À partir du treizième, elle gagne de l’argent.",C,[('Avec 10','hl','B11:B11')]),
("Maintenant, faites varier un chiffre. Le loyer augmente, et les charges fixes passent à 10 800 euros ? Il faut 14 clients par jour, au lieu de 12.",'4 · Faire varier',[('10 800','type','C5','10 800 €'),('10 800','type','C6','45 €'),('10 800','type','C7','9 €'),('10 800','type','C8','36 €'),('Il faut','type','C9','300'),('Il faut','type','C10','22'),('14 clients','type','C11','14')]),
("Le prix moyen passe de 45 à 48 euros ? Il en faut 11. Trois euros de plus par client, et l’objectif du jour baisse.",'4 · Faire varier',[('','type','D5','9 000 €'),('48','type','D6','48 €'),('48','type','D7','9 €'),('48','type','D8','39 €'),('Il en faut','type','D9','231'),('Il en faut','type','D10','22'),('11','type','D11','11')]),
("Retenez-le : votre objectif bouge avec votre loyer, vos salaires et vos prix. Refaites le calcul à chaque changement.",'4 · Faire varier',[('','ov','levier'),('','it',1),('votre loyer','it',2),('vos prix','it',3)]),
("À vous. Additionnez vos charges fixes. Calculez votre marge par client. Et notez l’objectif du jour près de la caisse.",'À vous',[('','ov','action'),('Additionnez','it',1),('Calculez','it',2),('Et notez','it',3)]),
("La formation Rentabilité explique le seuil et la marge de sécurité, pas à pas. Le lien est sous la vidéo. Et vous, combien de clients par jour vous faut-il ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
