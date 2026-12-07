# Schéma entité-relation de la base `cds.db`

Base SQLite issue de `chinook.db`, avec tables, colonnes et index traduits en français.

## Vue d'ensemble des relations

```
 employes ──┐ (superieur_id : auto-référence)
   │  ▲_____│
   │ 1
   │
   N
 clients ──1───N── factures ──1───N── lignes_facture ──N───1── pistes
                                                                 │
                       artistes ──1──N── albums ──1──N───────────┤
                                                                 │
                                    genres ──1──N────────────────┤
                                                                 │
                                    types_media ──1──N───────────┤
                                                                 │
              listes_lecture ──1──N── listes_lecture_pistes ──N──1┘
```

## Détail des tables

`PK` = clé primaire, `FK` = clé étrangère.

```
┌─────────────────────────────┐        ┌─────────────────────────────┐
│ artistes                    │        │ albums                      │
├─────────────────────────────┤        ├─────────────────────────────┤
│ PK artiste_id               │ 1────N │ PK album_id                 │
│    nom                      │        │    titre                    │
└─────────────────────────────┘        │ FK artiste_id  → artistes   │
                                       └──────────────┬──────────────┘
                                                      │ 1
                                                      N
┌─────────────────────────────┐        ┌──────────────┴──────────────┐
│ genres                      │        │ pistes                      │
├─────────────────────────────┤        ├─────────────────────────────┤
│ PK genre_id                 │ 1────N │ PK piste_id                 │
│    nom                      │        │    nom                      │
└─────────────────────────────┘        │ FK album_id      → albums   │
┌─────────────────────────────┐        │ FK genre_id      → genres   │
│ types_media                 │ 1────N │ FK type_media_id → types_media│
├─────────────────────────────┤        │    compositeur              │
│ PK type_media_id            │        │    duree_ms, octets         │
│    nom                      │        │    prix_unitaire            │
└─────────────────────────────┘        └───────┬─────────────┬───────┘
                                               │ 1           │ 1
                                               N             N
┌─────────────────────────────┐        ┌───────┴───────┐ ┌───┴─────────────────────────┐
│ listes_lecture              │        │ listes_lecture│ │ lignes_facture              │
├─────────────────────────────┤        │ _pistes       │ ├─────────────────────────────┤
│ PK liste_lecture_id         │ 1────N ├───────────────┤ │ PK ligne_facture_id         │
│    nom                      │        │PK,FK liste_   │ │ FK facture_id → factures    │
└─────────────────────────────┘        │  lecture_id   │ │ FK piste_id   → pistes      │
                                       │PK,FK piste_id │ │    prix_unitaire, quantite  │
                                       └───────────────┘ └──────────────┬──────────────┘
                                                                        │ N
                                                                        1
┌─────────────────────────────┐        ┌─────────────────────────────┐  │
│ clients                     │        │ factures                    ├──┘
├─────────────────────────────┤        ├─────────────────────────────┤
│ PK client_id                │ 1────N │ PK facture_id               │
│    prenom, nom, societe     │        │ FK client_id → clients      │
│    adresse, ville, region   │        │    date_facture             │
│    pays, code_postal        │        │    adresse_facturation      │
│    telephone, fax, email    │        │    ville_facturation        │
│ FK conseiller_id → employes │        │    region_facturation       │
└──────────────▲──────────────┘        │    pays_facturation         │
               │ N                     │    code_postal_facturation  │
               1                       │    total                    │
┌──────────────┴──────────────┐        └─────────────────────────────┘
│ employes                    │
├─────────────────────────────┤
│ PK employe_id               │
│    nom, prenom, fonction    │
│ FK superieur_id → employes  │ (auto-référence)
│    date_naissance           │
│    date_embauche            │
│    adresse, ville, region   │
│    pays, code_postal        │
│    telephone, fax, email    │
└─────────────────────────────┘
```

## Relations

Lecture : « 1 → N » signifie qu'un enregistrement de la table parent correspond à plusieurs enregistrements de la table enfant.

| Table parent | Cardinalité | Table enfant | Clé étrangère |
|---|---|---|---|
| artistes | 1 → N | albums | `albums.artiste_id` |
| albums | 1 → N | pistes | `pistes.album_id` (facultatif) |
| genres | 1 → N | pistes | `pistes.genre_id` (facultatif) |
| types_media | 1 → N | pistes | `pistes.type_media_id` |
| employes | 1 → N | employes | `employes.superieur_id` (facultatif) |
| employes | 1 → N | clients | `clients.conseiller_id` (facultatif) |
| clients | 1 → N | factures | `factures.client_id` |
| factures | 1 → N | lignes_facture | `lignes_facture.facture_id` |
| pistes | 1 → N | lignes_facture | `lignes_facture.piste_id` |
| listes_lecture | N ↔ N | pistes | table de liaison `listes_lecture_pistes` |

La relation entre listes de lecture et pistes est de type plusieurs-à-plusieurs : une liste contient plusieurs pistes, et une piste peut figurer dans plusieurs listes. La table `listes_lecture_pistes` la matérialise, avec comme clé primaire le couple (`liste_lecture_id`, `piste_id`).

## Description des tables de la base `cds`

La base de données d'exemple `cds` (issue de `Chinook`) contient 11 tables, réparties comme suit :

* La table `employes` stocke les données des employés : identifiant, nom, prénom, etc. Elle contient aussi un champ nommé `superieur_id` qui indique qui dépend de qui (le supérieur hiérarchique).
* La table `clients` stocke les données des clients.
* Les tables `factures` et `lignes_facture` stockent les données de facturation. La table `factures` contient les en-têtes de factures, et la table `lignes_facture` contient les lignes de détail de chaque facture.
* La table `artistes` stocke les données des artistes. C'est une table simple qui contient l'identifiant et le nom.
* La table `albums` stocke les données relatives à une liste de pistes. Chaque album appartient à un seul artiste, mais un artiste peut avoir plusieurs albums.
* La table `types_media` stocke les types de médias, comme les fichiers audio MPEG et AAC.
* La table `genres` stocke les genres musicaux, comme le rock, le jazz, le metal, etc.
* La table `pistes` stocke les données des morceaux. Chaque piste appartient à un seul album.
* Les tables `listes_lecture` et `listes_lecture_pistes` : la table `listes_lecture` stocke les données des listes de lecture. Chaque liste de lecture contient une liste de pistes, et chaque piste peut appartenir à plusieurs listes de lecture. La relation entre les tables `listes_lecture` et `pistes` est de type plusieurs-à-plusieurs, et la table `listes_lecture_pistes` sert à représenter cette relation.

