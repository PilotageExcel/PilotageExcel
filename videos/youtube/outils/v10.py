from h import *
META=dict(file='/tmp/packs/calc/b3_services.xlsx',tabs=['SCENARIOS'],pied='Pack Entrepreneur Services · exemple fictif',
sheets={'SCENARIOS':dict(rows=[1,4,5,6,7,17,18,19,20,21,22,23,25,26,28],mc=4,cw=[330,120,120,120])},
ov={'hook':L('« Et si… ? »',('Et si un gros client part ?',''),('Et si le freelance augmente ses prix ?',''),('Et si tout se passe bien ?','')),
'plan':D('Trois histoires pour la même fin d’année',('Prudent',R,[['Ventes','− 10 %']]),('Central',N,[['Ventes','comme prévu']]),('Ambitieux',V,[['Ventes','+ 10 %']])),
'res':D('Excédent de l’année, selon le scénario',('Prudent',R,[['Il reste','13 256 €',R]]),('Central',N,[['Il reste','18 447 €']]),('Ambitieux',V,[['Il reste','22 262 €',V]])),
'action':L('Une décision par scénario',('Prudent : quelle dépense je reporte ?','À choisir maintenant, au calme'),('Central : quel objectif je suis ?','Un seul chiffre par mois'),('Ambitieux : où va le surplus ?','Réserve, prime ou investissement')),
'cta':CTA('Pack Entrepreneur Services','Fichier Excel, paiement unique','pilotageexcel.fr','Quel « et si » vous inquiète le plus ?')})
A='1 · Les hypothèses';B='2 · Le résultat';C='3 · Le seuil';E='4 · La trésorerie';G='5 · Décider'
S=[
("Vous dirigez une activité de services. Et si votre plus gros client partait demain ? Et si votre freelance augmentait ses prix ? La plupart des dirigeants y pensent la nuit. Nous allons le mettre dans Excel.",'',[('','ov','hook'),('Et si votre plus','it',1),('Et si votre freelance','it',2),('Nous allons','it',3)]),
("Une société de conseil fictive a terminé dix mois sur douze. Il lui reste deux mois. On va écrire trois histoires pour la fin d’année : une prudente, une centrale, une ambitieuse.",'',[('','ov','plan'),('une prudente','it',1),('une centrale','it',2),('une ambitieuse','it',3)]),
("Tout tient dans trois lignes jaunes. La variation des ventes : moins 10 % en version prudente, plus 10 % en version ambitieuse.",A,[('','ov',''),('','sheet','SCENARIOS'),('','cam','A1:D20'),('La variation','hl','A5:D5'),('moins 10','hl','B5:B5'),('plus 10','hl','D5:D5')]),
("La variation des coûts : et si les freelances coûtaient 5 % de plus ? Et la variation des charges fixes : une hausse de 5 % dans le scénario prudent.",A,[('La variation','hl','A6:D6'),('5 % de plus','hl','B6:B6'),('Et la variation','hl','A7:D7')]),
("Excel garde les dix mois déjà réalisés, et n’applique ces hypothèses qu’aux deux mois qui restent. On ne réécrit pas le passé.",A,[('','hl','')]),
("Descendons au résultat. L’excédent brut, c’est ce que l’activité dégage avant l’impôt et les amortissements. Scénario central : 18 447 euros.",B,[('','cam','A17:D28'),('L’excédent','hl','A23:D23'),('18 447','hl','C23:C23')]),
("Scénario prudent : 13 256 euros. Scénario ambitieux : 22 262 euros. Entre le pire et le meilleur, 9 006 euros d’écart, pour deux mois seulement.",B,[('','ov','res'),('Scénario prudent','it',1),('13 256','it',2),('Scénario ambitieux','it',3)]),
("Regardez aussi la marge de sécurité. C’est la baisse de ventes que l’entreprise peut supporter avant de perdre de l’argent. 8,3 % en version prudente, 13,3 % en version ambitieuse. C’est peu, dans les deux cas.",C,[('','ov',''),('','sheet','SCENARIOS'),('','cam','A17:D28'),('la marge','hl','A26:D26'),('8,3','hl','B26:B26'),('13,3','hl','D26:D26')]),
("Dernière ligne : la trésorerie estimée fin décembre. Même en version prudente, il reste 42 834 euros. L’entreprise peut dormir tranquille cette année. Mais elle sait qu’elle doit remonter ses marges.",E,[('Dernière','hl','A28:D28'),('42 834','hl','B28:B28')]),
("Un scénario sert à préparer une décision. Dans le prudent, quelle dépense reportez-vous ? Dans le central, quel chiffre suivez-vous ? Dans l’ambitieux, que faites-vous du surplus ? Répondez maintenant, au calme.",G,[('','ov','action'),('Dans le prudent','it',1),('Dans le central','it',2),('Dans l’ambitieux','it',3)]),
("Les scénarios font partie du pack Entrepreneur Services. Le lien est sous la vidéo. Et vous, quel « et si » vous inquiète le plus ? Dites-le en commentaire.",'',fin(('Les scénarios','Le lien','Et vous'))),
]
