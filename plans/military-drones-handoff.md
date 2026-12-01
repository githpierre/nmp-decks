# Military Drones : passation (1er déc. 2026, 19 h)

Cette conversation construit SEULE le deck Military Drones, de A à Z, jusqu'au PDF.
eVTOL est fait en parallèle par une autre conversation (session …01VFX8VzWqxguC6LG4EzGAv4) : ne touche ni à `decks/evtol`, ni à `plans/evtol.yaml`.

## 0. Pour commencer
1. Charge le skill `nmp-deck-html`. Lis `PROTOCOL.md` et `RULES.md` du dépôt en entier.
2. Parle français à Pierre.
3. GitHub : Pierre te donne accès à tous ses dépôts githpierre/… en lecture ET en push, sans redemander.
   - Attache et clone (add_repo, access « push ») : nmp-decks, nmp-seo, nmp-logos, nmp-product-pages, nmp-pages, dans /home/claude.
   - Test : pousse un `tmp_test_<date>.txt` sur main, supprime-le, pousse, et dis à Pierre que ça marche.
   - Push toujours par : `git fetch -q origin main && git rebase -q FETCH_HEAD; git push -q origin HEAD:main`.
     La conversation eVTOL pousse sur le même dépôt. En cas de conflit dans RULES.md ou MARKETS.md, garde les deux côtés.
   - Un correctif de code commun (templates, fixlib, outils) : le noter dans MARKETS.md « pending common fixes ».
4. `pip install jinja2 pyyaml playwright pillow --break-system-packages` puis `python3 -m playwright install chromium`.

## 1. Ce que Pierre a décidé (1er déc.)
- **Tu fais la recherche toi-même.** Ne lui donne PAS de prompts.
  - Génère les prompts comme d'habitude : `plans/military-drones.yaml`, puis `tools/make_market_prompts.py --spec plans/military-drones.yaml --out /home/claude/prompts_md`.
  - Exécute chaque prompt toi-même : recherche web, un agent par chapitre (accord de Pierre, RULES « Research by agents »), avec un fichier de faits partagé.
  - Écris les résultats sous les mêmes noms dans `decks/military-drones/research/`, puis `tools/check_results.py decks/in-vivo-car-t decks/military-drones/research/*.md` jusqu'à 0 problème.
  - Sa règle « pas de petits WebFetch » est levée pour ce deck.
  - Donne-lui l'estimation de tokens en une ligne, puis lance sans attendre.
- **Tu choisis les segments toi-même** (« elle peut choisir les catégories »). Annonce-les à Pierre en une ligne, sans question.
  - Douleur : partir des 5 groupes de la S04 en ligne (Infantry squads, Artillery units, Special forces, Border guards, Navy crews), pour rester cohérent avec la page.
  - Création de valeur : 6 au plus, tirés des 8 catégories de la base. Proposition : ISR drones, Strike drones (EW rangé ici), Loitering munitions, Interceptor drones, Autonomy and swarm software, Cargo drones.
  - Contrôle SEGMENT WORD TOO LONG : aucun mot de plus de 10 lettres.
- **La base n'est PAS mise à jour.** Levées cherchées jusqu'au 14/11 (17 jours d'écart au 1er déc.). Dis-le une fois et continue.
  - Ce que contient la base n'est jamais rediscuté (RULES, 1er déc.). Un doute va dans une note .md pour la conversation de la base, jamais en question à Pierre.
- **Google Trends : Pierre t'enverra les CSV plus tard.** Commence sans.
  - Termes prévus : « military drones » (celui de la S02 en ligne) et « drone warfare », 5 ans, monde entier.
  - En attendant, garde la jumelle ed039p de live.yaml. Quand les CSV arrivent : coupure au 2025-07-27, règles Trends de RULES.

## 2. État de départ (vérifié le 1er déc.)
- Rien n'est construit. `decks/military-drones/` ne contient que la préparation de novembre : `cover.yaml`, `cover_slide.json`, `extras.yaml` (pp_s06) et `live.yaml`.
- Le marché n'est pas dans MARKETS.md. On part de zéro, avec le pipeline actuel.
- Marché : uuid 55, handle `military-drones`.
  - Libellé de pied de page : « M I L I T A R Y    D R O N E S » (ligne 56 de data/market_labels.txt).
  - Nom du PDF : « Military Drones - Q4 2026 - newmarketpitch.com ©.pdf ».
- Page produit : https://newmarketpitch.com/pages/military-drones.
  - 13 slides en ligne : S01-01, S01-02 frise, S02 Trends, S03-01, S04 à S12. Pas de donut S03-02.
  - URLs dans `nmp-product-pages/slides/manifest.csv`.
- live.yaml a déjà : ed058, ed099p, ed142p, ed148p, ed168p, ed171p, ed209p, ed007p, ed039p et ed052p.
  - Relis chaque texte contre l'image en ligne : l'OCR de novembre fait des erreurs (OCR GARBLE).
  - Toute slide en ligne doit avoir sa jumelle (« live.yaml: slide not in deck » bloque --png).
- Définition (v3) : nmp-seo `market_definitions.csv`. Elle inclut les drones intercepteurs (TYTAN, Alta Ares, Origin Robotics, Fortem). Catégories : `market_categories.csv`.
- Base : 101 sociétés, 8 catégories.
- `tools/borderline.py military-drones` :
  - en tête Anduril, Helsing, Shield AI, Quantum Systems, Mach Industries, UFORCE, STARK, Cambridge Aerospace, Skydio, Neros ;
  - TEKEVER et AEVEX sont « non-startup » : gardés dans la base, hors slides startups.

## 3. Pipeline (celui de RL environments, 30 nov. : le modèle le plus récent et complet)
1. `plans/military-drones.yaml` : copie `plans/rl-environments.yaml` et réécris TOUT.
   - Champs : sources_hint, segments, retarget (iv_pipeline, iv_deals, iv_fda, iv_safety), signal_angles, killers_brief, examples, live_twins.
   - `model_words` : retire les mots légitimes du marché.
2. Recherche par agents dans `research/`, puis un `research_fix.py`.
   - Le script repart toujours des originaux, avec des corrections ancrées.
3. Chapitres 01, 04 et 06 écrits par toi : `evergreen/w01.py`, `w04.py`, `w06.py` et `chk*.py`, sur le modèle de `decks/rl-environments/evergreen/`. Vérifie jusqu'à 0.
4. `import.args` (copie celui de rl-environments) et `cat_short.yaml` (8 catégories rangées dans les segments, noms de 29 caractères au plus).
5. `tools/make_market_demo.py --spec plans/military-drones.yaml`.
   - `tools/make_db_slides.py military-drones --name "military drones"`, avec un `db_text.yaml`.
   - `tools/pp/s09_from_base.py military-drones ed168p --today 2026-12-01`.
6. Sources : `tools/draft_sources_key.py`, puis `sources_key.yaml` (20 lignes), puis `tools/build_sources.py`. Ajoute les éditeurs GUESSED au PUB.
7. Extras : ed032 avec 7 signaux, chacun suivi de sa slide SIGNAL, plus 3 à 5 autres.
   - Un même design au plus 2 fois.
   - `link` du pp_s06 à écrire.
   - S11 et survivants en extras si la page en a.
8. `tools/rebuild.sh military-drones --fast` jusqu'à « 0 issues » et « 0 layout issues ».
   - Puis UN `--png`, et passe visuelle de toutes les slides sur des planches de 6.
   - Jamais deux builds en même temps dans ta session.
9. Page de revue des slides complémentaires, puis du deck entier : Pierre valide.
   - Puis le PDF.
   - Puis une ligne dans MARKETS.md.
   - Puis remplacement des jumelles changées sur la page produit : export_twins, alpha_guard, stagedUpload, fileUpdate, `?v` dans les encarts, manifest et journal. Vérifie la boutique branchée (get-shop-info) avant toute écriture.

## 4. Pièges déjà rencontrés
- ed052p (taille S03) : se recale sur ed045 et ed051 de la recherche. Signale l'écart avec le chiffre en ligne (25 Md$, TCAC 12 %).
- Radar S01 : une société du coin « hors marché » que la définition inclut quitte le coin. Les intercepteurs sont DANS la définition v3. Le contrôle OUTSIDE PLAYER bloque le build.
- Libellés en capitales : même nombre de lignes, mots de 11 lettres au plus.
- ed011 : vérifie les paires acronyme et texte (REVIEW).
- Titre de ed166p : il sort souvent sur 3 lignes.
- Carte ed183 : nomme un pays (UKRAINE, ISRAEL), pas une région vague.
- Chaque remarque de Pierre devient une ligne de RULES.md et un contrôle.
- Messages à Pierre : explication, puis « À faire pour toi », puis `---`, puis uniquement des questions numérotées.
