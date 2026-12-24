from h import *
META=dict(file='/tmp/packs/calc/p1_services.xlsx',tabs=['IMPORT_BANQUE','IMPORT_REGLES','TRESORERIE'],pied='Pack Essentiel Services · exemple fictif',
sheets={'IMPORT_BANQUE':dict(cols=['A','C','D','AG','AJ'],rows=[1]+list(range(9,41)),cw=[120,390,130,150,210],head=2,journal=1),
'IMPORT_REGLES':dict(cols=['A','B','C'],rows=[1]+list(range(6,24)),cw=[260,260,260]),
'TRESORERIE':dict(mr=34,mc=14,A=330,w=88,fz=1,mrow=4)},
ov={'hook':L('Le classement à la main',('Ouvrir le relevé','Ligne par ligne'),('Recopier chaque montant','Avec le risque d’erreur'),('Recommencer le mois suivant','161 opérations dans cet exemple')),
'plan':L('Un relevé classé en trois gestes',('Exporter','Depuis le site de votre banque'),('Coller','Dans l’onglet prévu'),('Relire','Et corriger si besoin')),
'export':L('Dans votre banque en ligne',('Cherchez « Exporter » ou « Télécharger »','Souvent en haut de la liste des opérations'),('Choisissez CSV ou Excel','Pas le PDF'),('Prenez toute l’année','De janvier à aujourd’hui')),
'relire':L('Ce que vous vérifiez',('Les gros montants','Un loyer rangé en fournisseurs fausse tout'),('Les virements entre vos comptes','Ce ne sont pas des ventes'),('Les libellés inconnus','Une règle, et c’est réglé pour l’année')),
'cta':CTA('Pack Essentiel Services','Fichier Excel, paiement unique','pilotageexcel.fr','Combien de temps y passez-vous ?')})
A='1 · Exporter';B='2 · Coller';C='3 · Relire';E='4 · Lire'
S=[
("Vous dirigez une petite entreprise, et vous recopiez encore votre relevé bancaire à la main dans Excel ? Voici comment ne plus rien ressaisir.",'',[('','ov','hook'),('vous recopiez','it',1),('à la main','it',2),('Voici','it',3)]),
("Dans cet exemple fictif, une société de conseil a 161 opérations sur dix mois. Nous allons les classer en trois gestes : exporter, coller, relire.",'',[('Nous allons','ov','plan'),('exporter','it',1),('coller','it',2),('relire','it',3)]),
("Premier geste : exporter. Sur le site de votre banque, cherchez le bouton Exporter ou Télécharger. Choisissez le format CSV ou Excel, pas le PDF. Et prenez toute l’année.",A,[('','ov','export'),('cherchez','it',1),('Choisissez','it',2),('Et prenez','it',3)]),
("Deuxième geste : coller. Ouvrez le fichier de la banque, copiez tout, et collez dans l’onglet Import banque. La date, le libellé et le montant suffisent.",B,[('','ov',''),('','sheet','IMPORT_BANQUE'),('','cam','A1:AJ20'),('','cur','A10'),('et collez','rows',10,40,.6,'A,C,D'),('La date','hl','A9:A9'),('le libellé','hl','C9:C9'),('le montant','hl','D9:D9')]),
("Maintenant, regardez à droite. Pour chaque ligne, Excel indique le sens : encaissement ou décaissement. Puis il propose une catégorie.",B,[('regardez','rows',10,40,1.6,'AG'),('le sens','hl','AG9:AG9'),('Puis il','rows',10,40,1.6,'AJ'),('une catégorie','hl','AJ9:AJ9')]),
("Le prélèvement de la société immobilière devient un loyer. Hiscox devient une assurance. L’Urssaf devient une cotisation. Vous n’avez rien tapé.",B,[('Le prélèvement','hl','A10:AJ10'),('Hiscox','hl','A11:AJ11'),('L’Urssaf','hl','A17:AJ17'),('Vous n’avez','hl','')]),
("Comment fait-il ? Avec des règles simples. Un mot trouvé dans le libellé, une catégorie. S’il lit remise CB, c’est un client. Vous pouvez ajouter vos propres mots.",'2 · Les règles',[('','sheet','IMPORT_REGLES'),('','cam','A1:C16'),('Un mot','hl','A6:A6'),('une catégorie','hl','B6:C6'),('S’il lit','cam','A6:C23'),('remise CB','hl','A18:C18'),('Vous pouvez','hl','')]),
("Troisième geste : relire. Vérifiez d’abord les gros montants. Puis les virements entre vos comptes, car ce ne sont pas des ventes. Enfin, les libellés que vous ne reconnaissez pas.",C,[('','ov','relire'),('Vérifiez','it',1),('Puis les','it',2),('Enfin','it',3)]),
("Et voici le résultat. Dans l’onglet Trésorerie, chaque opération est dans sa ligne et dans son mois. Les clients, les salaires, le loyer, la TVA.",E,[('','ov',''),('','sheet','TRESORERIE'),('','camx','B5:K20'),('Les clients','hl','A6:K6'),('les salaires','hl','A15:K15'),('le loyer','hl','A14:K14'),('la TVA','hl','A18:K18')]),
("Descendez en bas du tableau. Fin octobre, il reste 38 725 euros. Et le point le plus bas de l’année était en septembre : 17 828 euros.",E,[('','camx','E26:K34'),('Fin octobre','hl','K31:K31'),('Et le point','hl','J31:J31')]),
("Le mois prochain, vous collez le nouveau relevé, vous relisez les nouvelles lignes, et tout se met à jour.",E,[('vous collez','sheet','IMPORT_BANQUE'),('vous collez','cam','A1:AJ20'),('vous relisez','hl','AJ9:AJ16')]),
("Ces onglets font partie du pack Essentiel Services. Le lien est sous la vidéo. Et vous, combien de temps passez-vous sur votre relevé chaque mois ? Dites-le en commentaire.",'',fin(('Ces onglets','Le lien','Et vous'))),
]
