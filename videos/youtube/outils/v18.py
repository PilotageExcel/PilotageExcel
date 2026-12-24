from h import *
META=dict(file='/tmp/packs/calc/p3_services.xlsx',tabs=['RATIOS_FINANCIERS'],pied='Pack Entrepreneur Services · exemple fictif',
sheets={'RATIOS_FINANCIERS':dict(rows=[1,3,4,6,7,9,10,12,14,25,26,27,28],mc=3,cw=[360,130,290],nom='RATIOS',txt={'B28':'1,6'})},
ov={'hook':D('La même entreprise, deux avis',('L’avis du dirigeant',V,[['Ventes','216 901 €'],['Il dit','« Tout va bien »']]),('L’avis des ratios',R,[['Marge de sécurité','7 %',R],['Ils disent','« Fragile »']])),
'plan':L('Cinq questions',('Mes missions rapportent-elles ?','Taux de marge'),('Mon activité dégage-t-elle de l’argent ?','Excédent brut'),('Que reste-t-il à la fin ?','Rentabilité nette'),('Quelle baisse puis-je supporter ?','Marge de sécurité'),('Combien de mois puis-je tenir ?','Autonomie')),
'bilan':D('Le bilan de santé',('Ce qui va bien',V,[['Taux de marge','60,3 %',V]]),('À renforcer',R,[['Sécurité et autonomie','7 % · 1,6 mois',R]])),
'action':L('Un seul ratio à améliorer cette année',('L’autonomie : garder une réserve','Un virement automatique chaque mois'),('La sécurité : augmenter la marge','Ou réduire une charge fixe'),('Revenir dans trois mois','Même tableau, même jour')),
'cta':CTA('Pack Entrepreneur Services','Fichier Excel, paiement unique','pilotageexcel.fr','Combien de mois pouvez-vous tenir ?')})
A='1 · Marge';B='2 · Excédent';C='3 · Rentabilité';E='4 · Sécurité';G='5 · Autonomie'
S=[
("Dirigeants, votre chiffre d’affaires est bon, vous travaillez beaucoup, et vous dites que tout va bien ? Cinq ratios peuvent dire le contraire. En trois minutes, on va les lire ensemble.",'',[('','ov','hook'),('votre chiffre','it',1),('Cinq ratios','it',2)]),
("Un ratio, c’est une division qui répond à une question. Mes missions rapportent-elles ? Mon activité dégage-t-elle de l’argent ? Que reste-t-il à la fin ? Quelle baisse puis-je supporter ? Combien de mois puis-je tenir ?",'',[('','ov','plan'),('Mes missions','it',1),('Mon activité','it',2),('Que reste','it',3),('Quelle baisse','it',4),('Combien de','it',5)]),
("Voici une société de conseil fictive. Premier ratio : le taux de marge, 60,3 %. Sur 100 euros facturés, il en reste 60 après les coûts des missions. Excel le juge confortable.",A,[('','ov',''),('','sheet','RATIOS_FINANCIERS'),('','cam','A1:C14'),('le taux','hl','A6:C6'),('60,3','hl','B6:B6'),('Excel','hl','C6:C6')]),
("Deuxième ratio : l’excédent brut, 4,2 %. Une fois le loyer et les salaires payés, il ne reste que 4 euros sur 100. L’exploitation est fragile.",B,[('l’excédent','hl','A7:C7'),('4,2','hl','B7:B7'),('L’exploitation','hl','C7:C7')]),
("Troisième ratio : la rentabilité nette, 3,2 %. C’est ce qui reste après l’impôt. Un petit imprévu, et elle disparaît.",C,[('la rentabilité','hl','A9:C9'),('3,2','hl','B9:B9')]),
("Quatrième ratio, le plus parlant : la marge de sécurité. 7 %. Si les ventes baissent de plus de 7 %, l’entreprise perd de l’argent. Autour de 20 %, on respire. Ici, un seul client perdu suffit.",E,[('la marge','hl','A14:C14'),('7 %. Si','hl','B14:B14'),('Autour','hl','C14:C14')]),
("Cinquième ratio : l’autonomie. On divise l’argent du compte par les dépenses d’un mois. 38 725 euros, divisés par 23 761. L’entreprise peut tenir un mois et demi sans encaisser. Le repère courant est de trois mois.",G,[('','cam','A10:C28'),('l’autonomie','hl','A28:C28'),('38 725','hl','B26:B26'),('divisés','hl','B27:B27'),('L’entreprise','hl','B28:B28')]),
("Faisons le bilan. Les missions rapportent bien. Mais la sécurité et l’autonomie sont trop faibles. Les ventes, toutes seules, ne montraient rien de tout cela.",'Le bilan',[('','ov','bilan'),('Les missions','it',1),('Mais la','it',2)]),
("Ces repères ne sont pas des lois. Ils changent selon le métier. Comparez surtout votre entreprise avec elle-même, d’un trimestre à l’autre.",'Le bilan',[]),
("N’essayez pas de tout corriger. Choisissez un ratio. L’autonomie, avec une réserve chaque mois. Ou la sécurité, avec une meilleure marge. Et refaites le même tableau dans trois mois.",'À vous',[('','ov','action'),('L’autonomie','it',1),('Ou la','it',2),('Et refaites','it',3)]),
("Ces ratios se calculent tout seuls dans le pack Entrepreneur Services. Le lien est sous la vidéo. Et vous, combien de mois pouvez-vous tenir sans encaisser ? Dites-le en commentaire.",'',fin(('Ces ratios','Le lien','Et vous'))),
]
