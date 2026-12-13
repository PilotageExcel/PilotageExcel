# Plan de programmation 12 mois (Brevo + LinkedIn)

## Brevo
- manifest : campagnes/brevo/manifest.json (306 e-mails, semaines 2 à 52, 6 par semaine).
- Chaque modèle : templates_create_smtp_template avec htmlUrl = champ htmlUrl, sender {"id":1,"name":"Maliki · PilotageExcel"}, templateName = name, subject = subject, isActive true.
- Avant de créer : templates_get_smtp_templates pour ne pas recréer un nom existant (préfixe "CR S").
- Automatisations « Contenu régulier – Bloc N » (déclencheur manual_trigger), 4 semaines chacune : e-mail, P1D ×5, e-mail, P2D après le samedi ; fenêtre d'envoi lundi-samedi 09:00-18:00 Europe/Paris ; dernier pas start_another_workflow vers le bloc suivant.
- Blocs : S02-S05, S06-S09, … S50-S52. Créer du dernier au premier, activer chacun, puis ajouter à l'automatisation 2 (semaine 1) un délai P2D + start_another_workflow vers le bloc S02-S05.

## LinkedIn (Metricool, blogId 8175791)
- campagnes/linkedin/posts_fev_dec_2027.json : 270 posts, 1er février -> 11 décembre 2027, 10:00 Europe/Paris.
- createScheduledPost : providers linkedin, text, firstCommentText = comment, media = [image].
- Avant chaque lot : getScheduledPosts sur la période pour ne pas créer de doublon à 10:00.
