P='/tmp/packs/calc/p1_services.xlsx'
V=[25772,20190,23838,22198,16710,21184,11282,30889,32632,12208]
META=dict(file=P,tabs=['IMPORT_VENTES','IMPORT_BANQUE','RESULTAT','TRESORERIE','TABLEAU DE BORD'],pied='Pack Essentiel Services · exemple fictif',
sheets={
'IMPORT_VENTES':dict(cols=['A','B','C','D','E','AK'],rows=[1]+list(range(9,41)),cw=[100,110,230,280,120,240],head=2,journal=1),
'IMPORT_BANQUE':dict(cols=['A','C','D','AG','AJ'],rows=[1]+list(range(9,41)),cw=[120,390,130,150,210],head=2,journal=1),
'RESULTAT':dict(mr=44,mc=14,A=350,w=88,fz=1,mrow=3),
'TRESORERIE':dict(mr=34,mc=14,A=330,w=88,fz=1,mrow=4),
'TABLEAU DE BORD':dict(mr=16,mc=6,A=330,w=150)},
ov={
'hook':dict(type='barres',t='Ventes et résultat net par mois',lab=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.'],max=35000,min=-5000,pas=4,S=[dict(n='Ventes HT',c='#14305a',V=V[:9]),dict(n='Résultat net',c='#0f7b55',V=[4694,1301,2756,1516,-1453,230,-4400,3403,3504])]),
'duel':dict(type='duel',t='Plus de ventes, moins de résultat',items=[dict(t='Janvier',l=[['Ventes HT','25 772 €'],['Résultat net','4 694 €','#0f7b55']]),dict(t='Septembre',c='#b5382a',l=[['Ventes HT','32 632 €'],['Résultat net','3 504 €','#b5382a']])]),
'plan':dict(type='liste',t='Où part l’argent ?',items=[['Importer vos données','Factures et relevé bancaire'],['Lire la réponse','Résultat, marge, trésorerie'],['Prendre une décision','Une action, une date']]),
'part':dict(type='duel',t='Part de la sous-traitance dans les ventes',items=[dict(t='Janvier',l=[['5 670 ÷ 25 772','22 %','#0f7b55']]),dict(t='Septembre',c='#b5382a',l=[['13 705 ÷ 32 632','42 %','#b5382a']])]),
'action':dict(type='liste',t='Trois décisions possibles',items=[['Revoir le prix des missions sous-traitées','Le prix doit couvrir le freelance et votre marge'],['Fixer une part maximale de sous-traitance','Mission par mission, avant de signer'],['Demander un acompte au client','Avant d’engager le freelance']]),
'suivi':dict(type='liste',t='Une seule action à la fois',items=[['Choisissez une action',''],['Notez une date',''],['Vérifiez le taux de marge le mois suivant','']]),
'cta':dict(type='cta',t='Pack Essentiel Services',s='Fichier Excel, paiement unique',url='pilotageexcel.fr',q='Quelle charge a le plus augmenté chez vous ?')})
S=[
("Vous dirigez une entreprise de services, vos ventes montent, et pourtant il reste moins à la fin du mois ? Regardez cette entreprise. C’est un exemple fictif.",'',[('','ov','hook')]),
("En janvier, elle facture 25 772 euros et garde 4 694 euros. En septembre, elle facture 32 632 euros, son meilleur mois. Et elle ne garde que 3 504 euros.",'',[('','ov','duel'),('En janvier','it',1),('En septembre','it',2)]),
("Dans cette vidéo, on cherche où part l’argent, avec le pack Excel Essentiel Services. Vous verrez comment vos données entrent, où lire la réponse, et quelle décision prendre.",'',[('','ov','plan'),('comment vos','it',1),('où lire','it',2),('quelle décision','it',3)]),
("Premier point : vous n’avez pas à tout ressaisir. Vous exportez vos factures depuis votre logiciel, vous copiez, et vous collez dans l’onglet prévu.",'1 · Importer les ventes',[('','ov',''),('','sheet','IMPORT_VENTES'),('','cam','A1:AK20'),('Premier','cur','A10'),('vous collez','rows',10,40,.5,'A,B,C,D,E')]),
("Excel lit chaque ligne et propose une catégorie. Formation, forfait mensuel, conseil : 65 factures sont classées, pour 216 901 euros hors taxes.",'1 · Importer les ventes',[('propose','rows',10,40,1.6,'AK'),('propose','cam','C1:AK15'),('Formation','hl','AK10:AK10'),('forfait','hl','AK11:AK11'),('conseil','hl','AK12:AK12'),('65','cam','A1:AK20'),('65','hl','')]),
("Même chose avec votre relevé bancaire. Loyer, assurance, cotisations, fournisseurs : 161 opérations rangées automatiquement. Vous relisez, et vous corrigez si besoin.",'1 · Importer la banque',[('','sheet','IMPORT_BANQUE'),('','cam','A1:AJ20'),('Même','rows',10,40,.6,'A,C,D'),('Loyer','rows',10,40,1.4,'AG,AJ'),('Loyer','hl','A10:AJ10'),('assurance','hl','A11:AJ11'),('cotisations','hl','A17:AJ17'),('fournisseurs','hl','A18:AJ18'),('161','hl','')]),
("Ouvrez maintenant l’onglet Résultat. Il part du chiffre d’affaires, retire les charges variables, puis les charges fixes, et s’arrête sur le résultat net, mois par mois.",'2 · Lire le résultat',[('','sheet','RESULTAT'),('','cam','A1:N20'),('du chiffre','hl','A9:N9'),('retire','hl','A14:N14'),('puis','cam','A27:N44'),('puis','hl','A27:N27'),('s’arrête','hl','A43:N43')]),
("Suivez la ligne du taux de marge. C’est ce qu’il reste de chaque vente après les coûts de la mission. 71,5 % en janvier. 61,2 % en mai. 51,6 % en septembre.",'2 · Lire la marge',[('','camx','B9:J16'),('Suivez','hl','A16:J16'),('71,5','hl','B16:B16'),('61,2','hl','F16:F16'),('51,6','hl','J16:J16')]),
("Qu’est-ce qui a changé ? Regardez la sous-traitance. 5 670 euros en janvier. 13 705 euros en septembre. Les ventes ont augmenté, mais les freelances ont augmenté beaucoup plus vite.",'3 · Trouver la cause',[('','hl',''),('Regardez','hl','A11:J11'),('5 670','hl','B11:B11'),('13 705','hl','J11:J11'),('Les ventes','hl','A9:J9'),('mais les','hl','A11:J11')]),
("En janvier, la sous-traitance prenait 22 % du chiffre d’affaires. En septembre, 42 %. Voilà où est partie la marge.",'3 · Trouver la cause',[('','ov','part'),('En janvier','it',1),('En septembre','it',2)]),
("Et pendant ce temps, les charges fixes n’ont pas bougé : 12 157 euros chaque mois, que vous vendiez beaucoup ou peu.",'3 · Trouver la cause',[('','ov',''),('','sheet','RESULTAT'),('','camx','B18:J30'),('les charges fixes','hl','A27:J27')]),
("Passons à la trésorerie. En septembre, le meilleur mois de vente, le compte tombe à 17 828 euros. C’est le point le plus bas de l’année.",'4 · La trésorerie',[('','sheet','TRESORERIE'),('','cam','A1:N20'),('En septembre','camx','E26:K34'),('le compte','hl','J31:J31')]),
("Pourquoi ? Les freelances sont payés tout de suite, et les clients règlent plus tard. Ce mois-là, 35 293 euros sortent, et 31 000 euros rentrent.",'4 · La trésorerie',[('','hl',''),('35 293','hl','J29:J29'),('31 000','hl','J28:J28')]),
("Le tableau de bord réunit tout sur une page : 216 901 euros de ventes, 6 861 euros de résultat net, soit 3,2 % de rentabilité.",'5 · Tableau de bord',[('','sheet','TABLEAU DE BORD'),('','cam','A1:F16'),('216 901','hl','A5:B5'),('6 861','hl','A7:B7'),('3,2','hl','A8:B8')]),
("Alors, que décider ? Un, revoir le prix des missions confiées à des freelances. Deux, fixer une part maximale de sous-traitance par mission. Trois, demander un acompte avant de les engager.",'6 · Décider',[('','ov','action'),('Un, revoir','it',1),('Deux','it',2),('Trois','it',3)]),
("Choisissez une seule action, notez une date, et regardez le mois suivant si le taux de marge remonte.",'6 · Décider',[('','ov','suivi'),('Choisissez','it',1),('notez','it',2),('et regardez','it',3)]),
("Le pack Essentiel Services est disponible sur pilotageexcel.fr, en paiement unique. Le lien est sous la vidéo. Et dites-nous en commentaire : chez vous, quelle charge a le plus augmenté cette année ?",'',[('','ov','cta'),('Le pack','it',1),('sur pilotage','it',2),('Et dites-nous','it',3)]),
]
