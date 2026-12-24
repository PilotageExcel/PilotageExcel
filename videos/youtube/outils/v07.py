from h import *
K=['C','D']
META=dict(file='/tmp/yt/calc/compte.xlsx',tabs=['Compte'],pied='Exemple fictif · montants hors taxes',
sheets={'Compte':dict(mr=15,mc=4,cw=[230,120,120,100],nom='Compte de résultat')},
ov={'h0':L('Ce que l’on regarde d’habitude',('La première ligne','Les ventes'),('La dernière ligne','Le résultat'),('Et entre les deux ?','C’est là que se trouve la cause')),'hook':D('Le même atelier de menuiserie',('Ventes',V,[['Par rapport à l’an dernier','+ 10 000 €',V]]),('Résultat net',R,[['Par rapport à l’an dernier','− 1 500 €',R]])),
'plan':L('Cinq lignes, cinq questions',('Chiffre d’affaires','Combien ai-je vendu ?'),('Marge','Que reste-t-il après les achats ?'),('Excédent brut','Mon activité gagne-t-elle de l’argent ?'),('Résultat d’exploitation','Et après l’usure du matériel ?'),('Résultat net','Que reste-t-il à la fin ?')),
'fuite':D('Où sont passés les 10 000 € ?',('Achats',R,[['En plus','7 400 €',R]]),('Charges fixes',R,[['En plus','4 000 €',R]]),('Intérêts',N,[['En plus','600 €']])),
'action':L('Votre lecture en dix minutes',('Surlignez les cinq lignes','Les autres sont du détail'),('Écrivez l’an dernier à côté','L’écart compte plus que le montant'),('Cherchez la première ligne qui baisse','La cause est juste au-dessus')),
'cta':CTA('Formation Compte de résultat','Apprendre à lire ses comptes, en vidéos courtes','pilotageexcel.fr/formations','Quelle ligne regardez-vous en premier ?')})
A='1 · Le chiffre d’affaires';B='2 · La marge';C='3 · L’excédent brut';E='4 · Le résultat d’exploitation';G='5 · Le résultat net'
S=[
("Votre comptable vous a remis votre compte de résultat. Vous regardez la première ligne, la dernière, et vous le rangez ? Vous passez à côté de l’essentiel.",'',[('','ov','h0'),('la première','it',1),('la dernière','it',2),('Vous passez','it',3)]),
("Voici un atelier de menuiserie fictif. Ses ventes montent de 10 000 euros. Et pourtant, son résultat baisse de 1 500 euros. La réponse tient en cinq lignes.",'',[('','ov','hook'),('Ses ventes','it',1),('Et pourtant','it',2)]),
("Chiffre d’affaires, marge, excédent brut, résultat d’exploitation, résultat net. Chaque ligne répond à une question.",'',[('','ov','plan'),('Chiffre','it',1),('marge','it',2),('excédent','it',3),('résultat d’','it',4),('résultat net','it',5)]),
("Première ligne : le chiffre d’affaires. C’est tout ce que vous avez facturé, hors taxes. 170 000 euros l’an dernier, 180 000 cette année. Bonne nouvelle, mais ce n’est pas encore votre argent.",A,[('','ov',''),('','sheet','Compte'),('','cam','A1:D15'),('C’est tout','hl','A5:C5'),('170 000','hl','B5:B5'),('180 000','hl','C5:C5'),('Bonne','hl','D5:D5')]),
("Deuxième ligne : la marge. On retire les achats et la sous-traitance. Le bois, les ferrures, le poseur extérieur. Il reste 108 000 euros.",B,[('On retire','hl','A6:D6'),('Il reste','hl','C7:C7')]),
("Regardez l’écart. Les ventes montent de 10 000 euros, mais la marge de 2 600 seulement. Sur 100 euros vendus, il restait 62 euros. Il en reste 60.",B,[('Les ventes','hl','D5:D5'),('mais la marge','hl','D7:D7'),('Sur 100','hl','A15:D15'),('62','hl','B15:B15'),('60.','hl','C15:C15')]),
("Troisième ligne : l’excédent brut. On retire le loyer, les salaires, l’assurance. Il passe de 19 400 à 18 000 euros. C’est ici que la baisse apparaît.",C,[('On retire','hl','A8:D8'),('19 400','hl','B9:B9'),('18 000','hl','C9:C9'),('C’est ici','hl','D9:D9')]),
("Quatrième ligne : le résultat d’exploitation. On retire les amortissements, c’est-à-dire l’usure de vos machines et de votre camion. Ici, rien n’a changé : 6 000 euros par an.",E,[('On retire','hl','A10:D10'),('6 000','hl','C10:C10')]),
("Cinquième ligne : le résultat net. On retire les intérêts d’emprunt et l’impôt. Il reste 7 500 euros, contre 9 000 l’an dernier.",G,[('On retire','hl','A12:D13'),('7 500','hl','C14:C14'),('contre','hl','B14:B14')]),
("Alors, où sont passés les 10 000 euros de ventes en plus ? 7 400 euros dans les achats. 4 000 euros dans les charges fixes. 600 euros dans les intérêts. Et l’impôt a baissé de 500 euros.",'La réponse',[('','ov','fuite'),('7 400','it',1),('4 000','it',2),('600 euros','it',3)]),
("Faites la même chose avec votre document. Surlignez les cinq lignes. Écrivez les chiffres de l’an dernier à côté. Puis cherchez la première ligne qui baisse. La cause est juste au-dessus.",'À vous',[('','ov','action'),('Surlignez','it',1),('Écrivez','it',2),('Puis cherchez','it',3)]),
("La formation Compte de résultat vous guide ligne par ligne. Le lien est sous la vidéo. Et vous, quelle ligne regardez-vous en premier ? Dites-le en commentaire.",'',fin(('La formation','Le lien','Et vous'))),
]
