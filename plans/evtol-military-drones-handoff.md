# eVTOL et Military drones : note de préparation (1er déc. 2026)

Note pour une nouvelle conversation qui fait les decks HTML de ces deux marchés.
Lire d'abord le skill `nmp-deck-html`, puis `PROTOCOL.md` et `RULES.md` en entier.
Parler français à Pierre.

## Priorité

1. **eVTOL en premier.** Un client vient de commander ce rapport.
2. **Military drones ensuite.**

## État de départ (vérifié le 1er déc.)

- **Aucun des deux decks n'est encore construit.**
  - `decks/evtol/` et `decks/military-drones/` ne contiennent que la préparation du 19-24 nov. : `cover.yaml`, `cover_slide.json`, `extras.yaml` (pp_s06) et `live.yaml`.
  - Il n'y a pas de deck à mettre à jour : on part de zéro, avec le pipeline actuel.
- **Pages produit déjà en ligne** (voir `nmp-product-pages/slides/manifest.csv`).
  - eVTOL : 13 slides (S01, S03-01, S03-02, S04 à S08, S09-01, S09-02, S10, S11, S12). Il n'y a pas de S02 Trends.
  - Military drones : 13 slides (S01-01, S01-02 frise des fondations, S02 Trends, S03-01, S04 à S12). Il n'y a pas de donut.
- **Jumelles prêtes dans live.yaml.**
  - eVTOL : seulement ed148p, ed168p, ed171p, ed209p, ed007p, ed052p. Il manque ed058 (S04), ed099p (S05) et ed142p (S07) : il faut les créer depuis les slides en ligne.
  - Military drones : ed058, ed099p, ed142p, ed148p, ed168p, ed171p, ed209p, ed007p, ed039p, ed052p.
  - Relire chaque texte de live.yaml : l'OCR de novembre a produit des erreurs. Sur Space economy, la note de ed171p venait d'une autre slide, et des noms de marché étaient en minuscules au mauvais endroit.
- **Base startups** (nmp-seo `data/startups`) :
  - levées cherchées jusqu'au 14/11 pour les deux marchés ;
  - eVTOL : 66 sociétés, 8 catégories ;
  - Military drones : 101 sociétés, 8 catégories.
  - Dire l'écart à Pierre au démarrage. Il met la base à jour lui-même, dans une autre conversation.
- **Ce qui est dans la base n'est pas rediscutable** (Pierre, 1er déc.). Une société, une levée, un statut ou une catégorie de la base se garde tel quel, sans poser la question.
  - Exemples : Joby et Archer cotés, Baykar sur la S12 de Military drones.
  - Un doute va dans une note .md pour la conversation de la base, jamais en question à Pierre.

## Ce que Pierre veut pour ces deux marchés

- **La recherche, c'est toi qui la fais.** Ne PAS donner les prompts à Pierre.
  - Générer les prompts comme d'habitude : `plans/<handle>.yaml` puis `tools/make_market_prompts.py --spec plans/<handle>.yaml --out /tmp/x`.
  - Exécuter chaque prompt toi-même (recherche web, agents si besoin).
  - Écrire les résultats au même format et sous les mêmes noms de fichiers dans `decks/<handle>/research/`.
  - Puis `tools/check_results.py decks/in-vivo-car-t decks/<handle>/research/*.md` jusqu'à 0 problème.
  - Donner à Pierre l'estimation de tokens avant de lancer, puisque c'est beaucoup de recherche.
- **Trends : Pierre enverra les CSV plus tard.** Commencer sans.
  - Military drones a déjà une S02 Trends en ligne (ed039p dans live.yaml). On la garde jusqu'aux CSV.
  - eVTOL n'en a pas. Si aucun terme n'est utilisable, pas de slide Trends.
- **Segments : c'est toi qui décides** (Pierre, 1er déc. 19 h : « je te fais confiance pour les catégories de clients et tout »). Tu les écris dans le plan et tu les annonces à Pierre en une ligne, sans question. Point de départ conseillé (ajuste si la recherche montre mieux) :
  - Military drones, douleur : les 5 groupes de la S04 en ligne (ci-dessous). Création de valeur, 6 segments : ISR drones, Strike drones (EW rangé ici), Loitering munitions, Interceptor drones, Autonomy and swarm software (Mission & Control + Swarm), Cargo drones.
  - eVTOL, douleur : Urban commuters, Airlines, Air ambulance services, Cargo shippers, Armed forces (à recaler sur la S04 en ligne quand tu crées ed058). Création de valeur, 6 segments : Passenger air taxis, Autonomous air taxis, Regional eVTOL, Personal eVTOL, Cargo eVTOL, Hybrid and hydrogen eVTOL (Emergency-response rangé dans Passenger air taxis).
  - Les noms détaillés ci-dessous restent valables pour `cat_short.yaml`.
  - Military drones : les 5 groupes de douleur de la S04 en ligne sont Infantry squads, Artillery units, Special forces, Border guards et Navy crews. Les garder par cohérence avec la page.
  - Military drones, catégories de la base : ISR Drones, Strike Drones, Loitering Munitions, Cargo & Logistics Drones, Electronic Warfare Drones, Swarm & Collaborative Drones, Drone Mission & Control Systems, Interceptor Drones. Les regrouper en 6 au plus.
  - eVTOL, catégories de la base : Passenger air taxis, Autonomous passenger, Regional passenger, Personal, Cargo and logistics, Hybrid-electric, Hydrogen-electric, Emergency-response. Les regrouper en 6 au plus. Pour la douleur, partir des acheteurs (opérateurs, compagnies aériennes, villes et vertiports, régulateurs, passagers, logisticiens) et de la S04 en ligne.

## Compléments du 1er déc. (19 h, conversation de Pierre)

- **GitHub.** Pierre te donne accès à tous ses dépôts githpierre/… en lecture et en push, sans redemander. Au démarrage : attache nmp-decks (add_repo, access « push »), pousse un `tmp_test_<date>.txt`, supprime-le aussitôt, pousse, et confirme à Pierre que ça marche (testé ici le 1er déc. : OK). Push toujours par `git fetch -q origin main && git rebase -q FETCH_HEAD; git push -q origin HEAD:main`.
- **Recherche.** Tu la fais toi-même, y compris les vérifications de faits (sa règle « pas de petits WebFetch » est levée pour ces deux decks). Donne l'estimation de tokens en une ligne, puis lance sans attendre de réponse.
- **Termes Trends demandés à Pierre** (5 ans, monde entier). Il les déposera dans `assets/trends/<handle>/<terme>.csv` ou te les donnera :
  - Military drones : « military drones » (terme de la S02 en ligne) et « drone warfare » ;
  - eVTOL : « evtol » et « air taxi » (« flying car » écarté : ambigu, jouets et films). Si les deux sont à 0 la plupart des semaines, pas de slide Trends (règle RULES).
  - Garder le terme générique qui monte le plus clairement, coupure au 2025-07-27 comme les autres decks.
- **Base : levées jusqu'au 14/11**, soit 17 jours d'écart au 1er déc. Le dire à Pierre au démarrage.
- **Bizarreries vues avec `tools/borderline.py`** (à écrire dans une note .md pour la conversation de la base, jamais en question à Pierre) :
  - eVTOL : AutoFlight, Volocopter, Aerofugia à 0 $ levé dans la base. Volocopter a levé plus de 500 M$ avant sa faillite de fin 2024 et son rachat par Wanfeng en 2025 ; AutoFlight a aussi levé avant 2024. La base n'est exhaustive que depuis 2024 : pas d'impact sur les slides par année, mais les « total levé » de ces sociétés sont faux si une slide les affiche.
  - eVTOL : les grands acteurs (Joby, Archer, Vertical, Eve, EHang, Wisk) sont hors startups. La seule grosse startup est Beta Technologies (1,9 Md$). Les slides « top startups » vont paraître maigres : c'est normal, la note le dit.
  - Military drones : TEKEVER et AEVEX sont « non-startup » (gardés en historique, hors slides).

## Pipeline (celui de RL environments et Space economy, 30 nov. et 1er déc.)

1. **`plans/<handle>.yaml`.** Copier `plans/space-economy.yaml` et tout réécrire : sources_hint, segments, retarget (iv_pipeline, iv_deals, iv_fda, iv_safety), signal_angles, killers_brief, examples, live_twins.
   - Retirer de `model_words` les mots légitimes du marché. Space a dû retirer sensor, nuclear et reactor.
2. **Résultats de recherche** dans `research/`, puis un `research_fix.py`.
   - Le script repart TOUJOURS des originaux.
   - Corrections ancrées (regex), pour éviter les doublons du type « Meta, Meta ».
   - Il enlève les guillemets des clés numériques et remet le nom du marché dans la bonne casse.
3. **Chapitres 01, 04 et 06 écrits par toi** :
   - `evergreen/w01.py`, `w04.py`, `w06.py`, sur le modèle de `decks/space-economy/evergreen/` ;
   - les vérifier avec `chk01/04/06.py` jusqu'à 0 problème ;
   - libellés en capitales : 9 ou 10 lettres par mot au plus.
4. **`import.args` et `cat_short.yaml`** : les 8 catégories de la base sont rangées dans les segments, chaque nom fait 29 caractères au plus.
5. **Deck démo et slides de la base.**
   - `tools/make_market_demo.py --spec plans/<handle>.yaml`
   - `tools/make_db_slides.py <handle> --name "<nom>"`, avec `db_text.yaml` copié de space-economy et ses phrases adaptées aux chiffres.
   - `tools/pp/s09_from_base.py <handle> ed168p --today AAAA-MM-JJ`
6. **Sources.** Écrire `sources_key.yaml` (20 lignes), lancer `tools/build_sources.py <handle>`, et ajouter les éditeurs « GUESSED » au PUB.
7. **Les slides du deck.**
   - `edits.yaml` : ed032 avec 7 signaux, et les drops nécessaires.
   - Extras via `evergreen/extras_writer.py` : 7 signaux dans l'ordre de ed032, plus 3 à 5 autres. Un même design au plus 2 fois.
   - `tools/pp_s11_extra.py <handle>` si une S11-02 est en ligne.
8. **Construction et vérification.**
   - `tools/rebuild.sh <handle> --fast` jusqu'à « 0 issues » et « 0 layout issues ».
   - Puis `--png`, et passe visuelle de TOUTES les slides sur des planches de 6.
   - PDF « eVTOL - Q4 2026 - newmarketpitch.com ©.pdf ». Pour l'autre : « Military Drones - … ».
9. **Page produit.**
   - Remplacer les jumelles qui ont changé : `export_twins`, alpha_guard, stagedUpload, fileUpdate, comparaison au pixel, `?v` dans les encarts via Matrixify, manifest et journal.
   - Vérifier la boutique avant toute écriture : New Market Pitch, ebd174-fe.

## Pièges déjà rencontrés (règles et contrôles en place)

- **ed173 :** les lignes sont les sociétés et les colonnes les capacités, avec des libellés de colonne sur 2 lignes. Le LLM a inversé l'ordre sur Space : il a fallu corriger.
- **ed052p (taille de la page) :** le recaler sur ed045 et ed051 de la recherche, puis signaler l'écart avec le chiffre en ligne. Pour Space, on est passé de 575 Md$ à 320 Md$.
- **Libellés en capitales :** même nombre de lignes dans une même slide (LABEL_LINES). Un mot seul face à des labels sur 2 lignes doit recevoir un 2e mot.
- **Carte ed183 :** nommer un pays connu (INDIA), pas « ASIA ».
- **Titre de ed166p :** il sort souvent sur 3 lignes, le reprendre dans edits.yaml.
- **Notes :** 2 lignes équilibrées et sous le maximum.
- **COVER_TEXT_ON_SUBJECT :** réduire le titre de la couverture (FemTech : 66 pt).
- **Marché coté ou acteur hors marché sur S01 :** le contrôle OUTSIDE PLAYER bloque le build.
- **Chaque remarque de Pierre** devient une ligne dans RULES.md et un contrôle.
