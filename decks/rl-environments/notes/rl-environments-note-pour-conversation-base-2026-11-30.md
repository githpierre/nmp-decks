# RL environments : note pour la conversation qui gère la base (30/11/2026)

Contexte : le deck RL environments et la page produit sont faits avec la base au 11/11. En les finissant, trois points touchent la base. Ce sont des propositions : à toi de décider, avec tes règles. Je ne change rien de mon côté.

## 1. Mercor, Series D de 750 M$ du 10/11/2026 (ligne `mercor-2026-11`)

- **État actuel** : la ligne existe, montant vide (décisions D20261118-04529 puis 04530). Raison notée : les 750 M$ comprennent une tender offer salariés de taille non publiée, donc la part primaire n'est pas connue. Les « Series D placements » d'environ 550 M$ (`mercor-2026-08`) sont comptés à part.
- **Pourquoi je pose la question** : sur le deck et la page, 2026 sort à 1,1 Md$ levés pour tout le marché, et la plus grosse levée affichée de Mercor est de 350 M$ (2025). Un lecteur qui connaît le marché a vu partout « Mercor lève 750 M$ à 20 Md$ » et peut croire qu'on l'a raté.
- **Ce que je voudrais** : savoir si le montant vide reste la bonne décision.
- **Options** :
  - A : garder vide, comme aujourd'hui. Les slides restent prudentes.
  - B : mettre 750 M$ avec une note « inclut une tender offer ».
  - C : n'enregistrer que la part primaire si une source sérieuse la donne.
- **Attention aux doublons** : vérifier que les 550 M$ d'août ne sont pas une partie des mêmes 750 M$ avant de choisir B.
- **Après la décision**, je relance les slides de levées (S09, signal « funding ») sans rien changer d'autre.

## 2. Turing (turing.com, États-Unis) absent de la base

- **Constat** : la base n'a que `turing-japan`, une autre société. La recherche du 30/11 cite Turing (turing.com) comme fournisseur d'environnements RL :
  - répliques d'applis d'entreprise (Jira, Salesforce, Zendesk) ;
  - environnements de bureau ;
  - réseau d'experts (https://www.turing.com/frontier-ai/rl-environments).
- **Où il est utilisé** : il figure sur la nouvelle slide S05 (comparaison tech).
- **Ce que je voudrais** : le tester avec le test « star » (fournisseur général de données d'entraînement cité par deux sources sérieuses comme fournisseur majeur d'environnements RL). S'il passe, l'ajouter avec ses levées.

## 3. Gray Swan AI (`gray-swan`) : dans la base, pas dans le marché RL environments

- **Constat** : la recherche le classe dans le segment « Security and safety ». C'est un fournisseur de tests adverses notés pour agents (https://docs.grayswan.ai/shade/how-shade-works).
- **Où il est utilisé** : son logo est sur le donut S03-02, comme seul exemple de ce segment.
- **Ce que je voudrais** : tester s'il entre dans le marché (catégorie « Cybersecurity & safety »). S'il est refusé, dis-le-moi et je change le logo du donut.

## Pour info, rien à faire

- Le domaine de Fleet AI est fleetai.com (correct dans la base). La recherche a donné fleet.ai par erreur ; je ne l'utilise pas.
