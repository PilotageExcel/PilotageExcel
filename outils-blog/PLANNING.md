# Blog PilotageExcel : planning et règles

Publication chaque lundi matin, 3 articles (un 4e seulement s'il est aussi solide). Prendre les prochaines lignes « à faire », puis les passer à « publié ».
Adapter l'ordre si Search Console ou l'actualité montre une meilleure demande. Quand il reste moins de 6 sujets, en ajouter 12.

| Lundi | Sujet (intention de recherche) | Pack | Formation | État |
|---|---|---|---|---|
| 24/12/2026 | Coût matière restaurant | performance-commerce | f07 | publié |
| 24/12/2026 | Rentable sans trésorerie | essentiel-services | f09 | publié |
| 24/12/2026 | Taux de marge et taux de marque | performance-commerce | f02 | publié |
| 24/12/2026 | Rotation des stocks | essentiel-commerce | f07 | publié |
| 24/12/2026 | Embaucher : chiffre d'affaires à trouver | entrepreneur-services | f12 | publié |
| 28/12/2026 | Calculer son BFR et ce qu'il immobilise | essentiel-services | f12 | publié |
| 28/12/2026 | Suivi des factures clients et relances (balance âgée) | essentiel-services | f09 | publié |
| 28/12/2026 | Fixer son taux journalier (TJM) en freelance | performance-services | f08 | publié |
| 04/01/2027 | Lire son compte de résultat quand on n'est pas comptable | performance-commerce | f03 | à faire |
| 04/01/2027 | Charges fixes et charges variables : les classer | performance-services | f04 | à faire |
| 04/01/2027 | Objectif de chiffre d'affaires mensuel et par jour | entrepreneur-commerce | f05 | à faire |
| 11/01/2027 | TVA et trésorerie : ne pas dépenser l'argent de la TVA | essentiel-commerce | f01 | à faire |
| 11/01/2027 | Écart entre budget et réel : l'analyser | entrepreneur-services | f05 | à faire |
| 11/01/2027 | Panier moyen : calcul et effet sur la marge | performance-commerce | f10 | à faire |
| 18/01/2027 | Combien se verser quand on est dirigeant de TPE | entrepreneur-services | f01 | à faire |
| 18/01/2027 | Marge d'un chantier artisan : prévu et réel | performance-services | f08 | à faire |
| 18/01/2027 | Remises et soldes : combien vendre en plus | performance-commerce | f02 | à faire |
| 25/01/2027 | Prix de vente d'un plat au restaurant | performance-commerce | f08 | à faire |
| 25/01/2027 | Investir ou attendre : délai de récupération | entrepreneur-commerce | f11 | à faire |
| 25/01/2027 | Augmenter ses prix sans se tromper | performance-services | f10 | à faire |
| 01/02/2027 | Masse salariale au restaurant : ratio et suivi | entrepreneur-commerce | f06 | à faire |
| 01/02/2027 | Rendez-vous de gestion mensuel en 45 minutes | performance-services | f06 | à faire |
| 01/02/2027 | Dépendance à un gros client : mesurer le risque | essentiel-services | f09 | à faire |
| 08/02/2027 | Inventaire de stock sur Excel | essentiel-commerce | f07 | à faire |
| 08/02/2027 | Trois scénarios de prévisionnel | entrepreneur-services | f12 | à faire |
| 08/02/2027 | Marge de sécurité : jusqu'où les ventes peuvent baisser | performance-commerce | f04 | à faire |
| 15/02/2027 | Tableau de bord de trésorerie : les chiffres à regarder chaque semaine (recherche vue dans Google) | essentiel-services | f09 | à faire |

## Méthode
1. Copier un ancien lot : `lots/2026-12-24.py` (textes) et `lots/2026-12-24-images.py` (dessins). Y mettre DATE, DATE_FR, les articles, LIENS (anciens guides vers les nouveaux).
2. `python3 images.py lots/X-images.py`, regarder /tmp/couvertures.jpg et /tmp/schemas.jpg.
3. `python3 articles.py lots/X.py`, puis `controle.py` sur ordinateur et téléphone, et regarder les captures.

## Règles
- Une question précise par article, sans doublon avec un guide existant. 600 à 1 000 mots utiles, exemple chiffré recalculé par script, formules Excel en français, tableau.
- Une couverture (1200 x 675) et deux schémas (1200 x 760) dessinés ici, couleurs du site. Aucun crédit Artlist. Aucun texte superposé.
- Un lien vers un pack, un vers une formation, un vers le pack Excel gratuit, 2 ou 3 guides liés. Prix relus dans le site.
- Exemples signalés comme fictifs. Aucun faux témoignage, aucun résultat client inventé, aucune promesse de gain.
- Règle légale, fiscale ou sociale : vérifiée le jour même sur un site officiel, avec le lien. Sinon ne pas l'écrire.
- Titre SEO de 65 caractères au plus, description de 130 à 155.
