from h import *
META=dict(file='/tmp/yt/calc/embauche.xlsx',tabs=['Cout','Demarrage'],pied='Exemple fictif · à adapter avec votre comptable',
sheets={'Cout':dict(mr=10,mc=3,cw=[220,110,290],nom='Coût',fm={'B8':'=SOMME(B5:B7)','B10':'=B8/B9'}),'Demarrage':dict(mr=9,mc=7,cw=[170]+[92]*6,nom='Démarrage',txt={'B5':'0 €','B6':'0 €'},fm={'B8':'=B6-B7','C9':'=B9+C8'})},
ov={'hook':D('Embaucher à 2 100 € brut',('Ce que l’on croit',N,[['Coût par mois','2 100 €']]),('Ce que l’on paie',R,[['Coût par mois','2 800 €',R]])),
'q':L('Trois questions avant de signer',('Combien coûte ce poste, vraiment ?','Salaire, cotisations, matériel'),('Combien faut-il vendre en plus ?','Chaque mois'),('Combien faut-il avancer ?','Pendant les premiers mois')),
'courbe':dict(type='courbe',t='Argent à avancer, mois après mois',V=[-2800,-4800,-6000,-6400,-6000,-5200],lab=['Mois 1','Mois 2','Mois 3','Mois 4','Mois 5','Mois 6'],min=-8000,max=0,pas=4,c=R,marks=[[3,'Mois 4 : 6 400 €',R,'bas']]),
'action':L('Avant la décision',('Demandez le coût exact à votre comptable','Des aides peuvent exister'),('Listez le travail déjà refusé','C’est la preuve du besoin'),('Mettez la réserve de côté','Avant la signature, pas après')),
'cta':CTA('Formations PilotageExcel','Décider avec des chiffres, en vidéos courtes','pilotageexcel.fr/formations','Pensez-vous à embaucher ?')})
A='1 · Le coût';B='2 · Les ventes';C='3 · L’avance'
S=[
("Vous êtes débordé, vous refusez des clients, et vous pensez à embaucher. Le salaire est de 2 100 euros brut. Mais ce poste ne va pas vous coûter 2 100 euros.",'',[('','ov','hook'),('Le salaire','it',1),('Mais ce','it',2)]),
("Avant de signer, posez-vous trois questions. Combien coûte ce poste ? Combien faut-il vendre en plus ? Et combien d’argent faut-il avancer au départ ?",'',[('','ov','q'),('Combien coûte','it',1),('Combien faut-il vendre','it',2),('Et combien','it',3)]),
("Prenons un atelier de réparation fictif. Première ligne : le salaire brut, 2 100 euros. Deuxième ligne : les cotisations de l’employeur, 525 euros ici. C’est une estimation, et votre comptable vous donnera le chiffre exact.",A,[('Première','ov',''),('Première','sheet','Cout'),('Première','cam','A1:C10')]+[('Première','type','B'+str(k),'') for k in range(6,11)]+[('2 100','type','B5','2 100 €'),('525','type','B6','525 €')]),
("Ajoutez le matériel, le téléphone, la tenue : 175 euros. Le poste coûte 2 800 euros par mois. Un tiers de plus que le salaire annoncé.",A,[('175','type','B7','175 €'),('2 800','type','B8','2 800 €')]),
("Faut-il donc vendre 2 800 euros de plus ? Non, bien davantage. Sur 100 euros vendus, l’atelier ne garde que 40 euros, une fois les pièces payées.",B,[('l’atelier','type','B9','40,0 %')]),
("2 800 divisé par 40 % : il faut 7 000 euros de ventes en plus, tous les mois. C’est la vraie question. Avez-vous assez de clients pour cela ?",B,[('7 000','type','B10','7 000 €')]),
("Troisième question : le démarrage. Le premier mois, la personne apprend. Elle n’apporte aucune vente. Le deuxième mois, 2 000 euros. Puis 4 000, 6 000, 8 000.",C,[('','sheet','Demarrage'),('','cam','A1:G9'),('Le premier','hl','B5:B5'),('Le deuxième','hl','C5:C5'),('Puis','hl','D5:F5')]),
("Comparez la marge et le coût. Pendant quatre mois, le poste coûte plus qu’il ne rapporte. Il devient rentable au cinquième mois.",C,[('la marge','hl','B6:G6'),('et le coût','hl','B7:G7'),('Pendant','hl','B8:E8'),('au cinquième','hl','F8:F8')]),
("Additionnez ces écarts. Au quatrième mois, l’atelier a avancé 6 400 euros. C’est la réserve qu’il doit avoir sur son compte avant de signer.",C,[('','ov','courbe'),('Au quatrième','it',1)]),
("Alors, faut-il embaucher ? Si vous refusez déjà pour 7 000 euros de travail chaque mois, et si vous avez la réserve, les chiffres sont avec vous. Sinon, commencez par un temps partiel, ou par un sous-traitant.",'4 · Décider',[]),
("Avant de décider, demandez le coût exact à votre comptable, car des aides peuvent exister. Listez le travail que vous avez refusé depuis trois mois. Et mettez la réserve de côté.",'4 · Décider',[('','ov','action'),('demandez','it',1),('Listez','it',2),('Et mettez','it',3)]),
("Nos formations vous aident à faire ces calculs vous-même. Le lien est sous la vidéo. Et vous, pensez-vous à embaucher cette année ? Dites-le en commentaire.",'',fin(('Nos formations','Le lien','Et vous'))),
]
