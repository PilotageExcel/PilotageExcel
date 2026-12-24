from h import *
META=dict(file='/tmp/yt/calc/remise.xlsx',tabs=['Remise'],pied='Exemple fictif · montants hors taxes',
sheets={'Remise':dict(mr=9,mc=4,cw=[210,120,130,130],nom='Remise',fm={'C5':'=B5*90%','C7':'=C5-C6','C8':'=ARRONDI.SUP(B7*B8/C7;0)','C9':'=C8/B8-1'})},
ov={'hook':D('10 % de remise',('Ce que voit le client',V,[['Sur le prix','− 10 %']]),('Ce que vous perdez',R,[['Sur votre marge','− 25 %',R]])),
'form':F('Combien vendre en plus ?','134 sacs au lieu de 100',['40 €','marge sans remise'],['30 €','marge avec remise',R,'÷'],['100','sacs vendus',N,'×']),
'cond':L('Une remise peut être utile si',('Elle fait venir de nouveaux clients','Pas ceux qui auraient acheté de toute façon'),('Elle vide un stock ancien','L’argent revient sur le compte'),('Elle a une date de fin','Sinon, elle devient votre prix')),
'alt':L('À la place d’une remise',('Un petit cadeau','Il vous coûte son prix d’achat, pas son prix de vente'),('Un lot','Deux articles, un seul avantage'),('Un service','Livraison, retouche, conseil')),
'cta':CTA('Pack Performance Commerce','Fichier Excel, paiement unique','pilotageexcel.fr','Faites-vous une remise pour les fêtes ?')})
A='1 · La marge';B='2 · Les ventes en plus';C='3 · 20 %'
S=[
("Commerçants, les promotions de fin d’année arrivent. Vous pensez faire 10 % de remise. Pour le client, c’est 10 % de moins. Pour vous, c’est un quart de votre marge.",'',[('','ov','hook'),('Pour le client','it',1),('Pour vous','it',2)]),
("Avant d’imprimer l’affiche, calculons combien de ventes en plus il vous faut, simplement pour gagner autant qu’avant.",'',[]),
("Voici une boutique de sacs fictive. Un sac se vend 100 euros. Il a coûté 60 euros. La marge est de 40 euros. La boutique en vend 100 par mois.",A,[('','ov',''),('','sheet','Remise'),('','cam','A1:D9')]+[('','type',c+str(k),'') for c in 'BCD' for k in range(5,10) if c+str(k)!='B9']+[('100 euros','type','B5','100 €'),('60 euros','type','B6','60 €'),('40 euros','type','B7','40 €'),('La boutique','type','B8','100')]),
("Avec 10 % de remise, le prix passe à 90 euros. Mais le fournisseur, lui, ne fait pas de remise. Le coût reste à 60 euros. La marge tombe à 30 euros.",A,[('90 euros','type','C5','90 €'),('60 euros','type','C6','60 €'),('30 euros','type','C7','30 €')]),
("10 euros de moins sur 40 : un quart de la marge est parti.",A,[('un quart','hl','B7:C7')]),
("Combien de sacs faut-il vendre pour rattraper cela ? Avant, 40 euros de marge. Maintenant, 30. Pour 100 sacs, il en faudra 134.",B,[('','ov','form'),('Avant','it',1),('Maintenant','it',2),('Pour 100','it',3),('134','it',4)]),
("34 % de ventes en plus. Juste pour gagner la même chose. Avec plus de travail, plus de stock, et plus d’emballages.",B,[('','ov',''),('','sheet','Remise'),('','cam','A1:D9'),('','type','C8','134'),('34 %','type','C9','34,0 %')]),
("Et avec 20 % de remise ? Le prix descend à 80 euros. La marge n’est plus que de 20 euros. Il faut vendre 200 sacs. Le double.",C,[('80 euros','type','D5','80 €'),('80 euros','type','D6','60 €'),('20 euros. Il','type','D7','20 €'),('200 sacs','type','D8','200'),('Le double','type','D9','100,0 %')]),
("Faut-il interdire les remises ? Non. Une remise est utile si elle fait venir de nouveaux clients, si elle vide un stock ancien, et si elle a une date de fin.",'4 · Décider',[('','ov','cond'),('si elle fait','it',1),('si elle vide','it',2),('et si elle','it',3)]),
("Et il y a d’autres idées. Offrez un petit cadeau : il vous coûte son prix d’achat, pas son prix de vente. Proposez un lot. Ou un service, comme la livraison ou une retouche.",'4 · Décider',[('','ov','alt'),('Offrez','it',1),('Proposez','it',2),('Ou un','it',3)]),
("Refaites ce tableau avec votre produit le plus vendu. Changez le prix et le coût. En deux minutes, vous saurez si votre promotion vaut la peine.",'À vous',[('','ov',''),('','sheet','Remise'),('','cam','A1:D9'),('Changez','hl','B5:B6'),('En deux','hl','B9:D9')]),
("Le pack Performance Commerce suit vos marges chaque mois, avant et après vos promotions. Le lien est sous la vidéo. Et vous, faites-vous une remise pour les fêtes ? Dites-le en commentaire.",'',fin(('Le pack','Le lien','Et vous'))),
]
