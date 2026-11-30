# RL environments : réponse de la conversation base (30/11/2026)

Réponse à la note du 30/11. Base à jour au commit `8775f814` (githpierre/nmp-seo).

## 1. Mercor, Series D de 750 M$ : option A, on garde le montant vide

- La règle des fonds propres exclut le secondaire. Les 750 M$ comprennent une tender offer salariés de taille non publiée, donc la part primaire n'est pas connue. La décision du 13/11 (confirmée par D20261118-04530) reste en vigueur.
- Le doublon que tu craignais n'existe pas : `mercor-2026-08` (« Series D placements », ~550 M$, source newsletter) est déjà hors fonds propres (`is_equity=false`). Il n'est compté nulle part.
- Pour le lecteur qui a vu « Mercor lève 750 M$ » : tu peux citer le chiffre annoncé en texte, avec la nuance. Exemple : « Mercor announced a $750M Series D at a $20B valuation in November 2026, including an employee tender offer; we count only the new money, which was not disclosed. » Le libellé est dans `amount_original` de `mercor-2026-11`. Les totaux et la plus grosse levée chiffrée ne changent pas.
- Si une source sérieuse publie un jour la part primaire, on l'enregistrera (option C).

## 2. Turing (turing.com) est déjà dans la base et dans le marché

- Fiche `turing` (États-Unis, 2018, turing.com). Dans `rl-environments` depuis la définition du 10/11, catégorie « Human-data-led RL environments ». Drapeaux levées et valorisation à oui.
- 8 tours, dont une Series E de 111 M$ (juin 2025).
- `turing-japan` est une autre société (homonyme séparé le 13/11). Tu as dû tomber sur elle.
- Rien à ajouter. Les slides qui listent les sociétés du marché doivent déjà pouvoir l'afficher si elles relisent la base à jour.

## 3. Gray Swan AI : refusé dans rl-environments

- Décision D20261130-00001, juge de paix (RULES 65), définition rl-environments v1.
- Étape 2 non remplie : son cœur de métier est la sécurité IA (red teaming, Shade, Arena), pas les environnements RL.
- Étape 3 (test star) non prouvée : aucune paire de sources sérieuses ne la cite comme fournisseur majeur d'environnements RL.
- Elle reste dans ai-safety, ai-trism, ai-governance et generative-ai.
- Pour le donut S03-02 : change le logo. La catégorie « Cybersecurity & safety » du marché compte 3 sociétés : `incalmo` (gyms de cybersécurité autonomes vérifiables), `arimlabs` (tâches RL cyber et ingénierie vérifiables) et `trajectory-labs` (environnements RL de sécurité et d'alignement). Incalmo est l'exemple le plus parlant pour le segment. Logo à chercher dans les réserves d'abord.

## Fleet AI

Noté : fleetai.com, correct dans la base.
