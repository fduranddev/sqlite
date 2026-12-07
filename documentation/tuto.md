## Obtenir une version récente de sqlite

```bash
sudo apt update
sudo apt install build-essential libreadline-dev zlib1g-dev wget

cd /tmp
# Prends l'URL de "sqlite-autoconf-XXXXXXX.tar.gz" sur https://www.sqlite.org/download.html
# (section "Source Code")
wget https://www.sqlite.org/AAAA/sqlite-autoconf-XXXXXXX.tar.gz
tar xzf sqlite-autoconf-*.tar.gz
cd sqlite-autoconf-*/

./configure --prefix=/usr/local
make -j"$(nproc)"
sudo make install
hash -r
sqlite3 --version
```

## Afficher la base de données courante:

```bash
sqlite3 db/cds.db 
SQLite version 3.37.2 2022-01-06 13:25:41
Enter ".help" for usage hints.
sqlite> .tables
albums                 factures               listes_lecture_pistes
artistes               genres                 pistes               
clients                lignes_facture         types_media          
employes               listes_lecture       
sqlite> .databases
main: /mnt/c/sqlite/db/cds.db r/w
sqlite> attach database "/mnt/c/sqlite/db/cds.db" AS cds;
sqlite> .databases
main: /mnt/c/sqlite/db/cds.db r/w
cds: /mnt/c/sqlite/db/cds.db r/w
```

## Afficher les tables

```bash
sqlite> .tables
albums                 factures               listes_lecture_pistes
artistes               genres                 pistes               
clients                lignes_facture         types_media          
employes               listes_lecture 

sqlite> .table '%es'
artistes               factures               listes_lecture_pistes
employes               genres                 pistes
```

## Afficher la structure d'une table

```bash
sqlite> .schema albums
CREATE TABLE albums (
    album_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    titre NVARCHAR(160) NOT NULL,
    artiste_id INTEGER NOT NULL,
    FOREIGN KEY (artiste_id) REFERENCES artistes (artiste_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE INDEX idx_album_artiste_id ON albums (artiste_id);
```

## Afficher la structure des tables

```bash
sqlite> .fullschema
CREATE TABLE artistes (
    artiste_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(120)
);
CREATE TABLE albums (
    album_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    titre NVARCHAR(160) NOT NULL,
    artiste_id INTEGER NOT NULL,
    FOREIGN KEY (artiste_id) REFERENCES artistes (artiste_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE employes (
    employe_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(20) NOT NULL,
    prenom NVARCHAR(20) NOT NULL,
    fonction NVARCHAR(30),
    superieur_id INTEGER,
    date_naissance DATETIME,
    date_embauche DATETIME,
    adresse NVARCHAR(70),
    ville NVARCHAR(40),
    region NVARCHAR(40),
    pays NVARCHAR(40),
    code_postal NVARCHAR(10),
    telephone NVARCHAR(24),
    fax NVARCHAR(24),
    email NVARCHAR(60),
    FOREIGN KEY (superieur_id) REFERENCES employes (employe_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE clients (
    client_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    prenom NVARCHAR(40) NOT NULL,
    nom NVARCHAR(20) NOT NULL,
    societe NVARCHAR(80),
    adresse NVARCHAR(70),
    ville NVARCHAR(40),
    region NVARCHAR(40),
    pays NVARCHAR(40),
    code_postal NVARCHAR(10),
    telephone NVARCHAR(24),
    fax NVARCHAR(24),
    email NVARCHAR(60) NOT NULL,
    conseiller_id INTEGER,
    FOREIGN KEY (conseiller_id) REFERENCES employes (employe_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE genres (
    genre_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(120)
);
CREATE TABLE types_media (
    type_media_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(120)
);
CREATE TABLE pistes (
    piste_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(200) NOT NULL,
    album_id INTEGER,
    type_media_id INTEGER NOT NULL,
    genre_id INTEGER,
    compositeur NVARCHAR(220),
    duree_ms INTEGER NOT NULL,
    octets INTEGER,
    prix_unitaire NUMERIC(10,2) NOT NULL,
    FOREIGN KEY (album_id) REFERENCES albums (album_id) ON DELETE NO ACTION ON UPDATE NO ACTION,
    FOREIGN KEY (genre_id) REFERENCES genres (genre_id) ON DELETE NO ACTION ON UPDATE NO ACTION,
    FOREIGN KEY (type_media_id) REFERENCES types_media (type_media_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE factures (
    facture_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    client_id INTEGER NOT NULL,
    date_facture DATETIME NOT NULL,
    adresse_facturation NVARCHAR(70),
    ville_facturation NVARCHAR(40),
    region_facturation NVARCHAR(40),
    pays_facturation NVARCHAR(40),
    code_postal_facturation NVARCHAR(10),
    total NUMERIC(10,2) NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients (client_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE lignes_facture (
    ligne_facture_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    facture_id INTEGER NOT NULL,
    piste_id INTEGER NOT NULL,
    prix_unitaire NUMERIC(10,2) NOT NULL,
    quantite INTEGER NOT NULL,
    FOREIGN KEY (facture_id) REFERENCES factures (facture_id) ON DELETE NO ACTION ON UPDATE NO ACTION,
    FOREIGN KEY (piste_id) REFERENCES pistes (piste_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE TABLE listes_lecture (
    liste_lecture_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nom NVARCHAR(120)
);
CREATE TABLE listes_lecture_pistes (
    liste_lecture_id INTEGER NOT NULL,
    piste_id INTEGER NOT NULL,
    CONSTRAINT PK_liste_lecture_piste PRIMARY KEY (liste_lecture_id, piste_id),
    FOREIGN KEY (liste_lecture_id) REFERENCES listes_lecture (liste_lecture_id) ON DELETE NO ACTION ON UPDATE NO ACTION,
    FOREIGN KEY (piste_id) REFERENCES pistes (piste_id) ON DELETE NO ACTION ON UPDATE NO ACTION
);
CREATE INDEX idx_album_artiste_id ON albums (artiste_id);
CREATE INDEX idx_client_conseiller_id ON clients (conseiller_id);
CREATE INDEX idx_employe_superieur_id ON employes (superieur_id);
CREATE INDEX idx_facture_client_id ON factures (client_id);
CREATE INDEX idx_ligne_facture_facture_id ON lignes_facture (facture_id);
CREATE INDEX idx_ligne_facture_piste_id ON lignes_facture (piste_id);
CREATE INDEX idx_liste_lecture_piste_piste_id ON listes_lecture_pistes (piste_id);
CREATE INDEX idx_piste_album_id ON pistes (album_id);
CREATE INDEX idx_piste_genre_id ON pistes (genre_id);
CREATE INDEX idx_piste_type_media_id ON pistes (type_media_id);
ANALYZE sqlite_schema;
INSERT INTO sqlite_stat1 VALUES('listes_lecture_pistes','idx_liste_lecture_piste_piste_id','8715 3');
INSERT INTO sqlite_stat1 VALUES('listes_lecture_pistes','sqlite_autoindex_listes_lecture_pistes_1','8715 623 1');
INSERT INTO sqlite_stat1 VALUES('listes_lecture',NULL,'18');
INSERT INTO sqlite_stat1 VALUES('lignes_facture','idx_ligne_facture_piste_id','2240 2');
INSERT INTO sqlite_stat1 VALUES('lignes_facture','idx_ligne_facture_facture_id','2240 6');
INSERT INTO sqlite_stat1 VALUES('factures','idx_facture_client_id','412 7');
INSERT INTO sqlite_stat1 VALUES('artistes',NULL,'275');
INSERT INTO sqlite_stat1 VALUES('albums','idx_album_artiste_id','347 2');
INSERT INTO sqlite_stat1 VALUES('employes','idx_employe_superieur_id','8 2');
INSERT INTO sqlite_stat1 VALUES('clients','idx_client_conseiller_id','59 20');
INSERT INTO sqlite_stat1 VALUES('genres',NULL,'25');
INSERT INTO sqlite_stat1 VALUES('types_media',NULL,'5');
INSERT INTO sqlite_stat1 VALUES('pistes','idx_piste_type_media_id','3503 701');
INSERT INTO sqlite_stat1 VALUES('pistes','idx_piste_genre_id','3503 141');
INSERT INTO sqlite_stat1 VALUES('pistes','idx_piste_album_id','3503 11');
ANALYZE sqlite_schema;
```

## Afficher tous les indexes

```bash
sqlite> .indexes
idx_album_artiste_id                    
idx_client_conseiller_id                
idx_employe_superieur_id                
idx_facture_client_id                   
idx_ligne_facture_facture_id            
idx_ligne_facture_piste_id              
idx_liste_lecture_piste_piste_id        
idx_piste_album_id                      
idx_piste_genre_id                      
idx_piste_type_media_id                 
sqlite_autoindex_listes_lecture_pistes_1
```

## Afficher l'indexe de la table albums

```bash
sqlite> .indexes albums
idx_album_artiste_id
```

## Exécuter une requête

```sql
sqlite> .mode column
.header on
.nullvalue NULL
sqlite> select * 
   ...> from albums
   ...> order by album_id
   ...> limit 3;
album_id  titre                                  artiste_id
--------  -------------------------------------  ----------
1         For Those About To Rock We Salute You  1         
2         Balls to the Wall                      2         
3         Restless and Wild                      2 
```

## Obtenir un fichier CSV exploitable avec LibreOffice Calc ou Excel.

```sql
sqlite> .headers on
sqlite> .mode csv
sqlite> .output /mnt/c/sqlite/db/albums.csv
sqlite> SELECT titre FROM albums;
sqlite> .output stdout
```

**À retenir :**

| Commande                    | Fonction                |
| --------------------------- | ----------------------- |
| `.output fichier`           | Rediriger les résultats |
| `.output stdout`            | Revenir au terminal     |
| `.read fichier.sql`         | Exécuter un script SQL  |
| `.import fichier.csv table` | Importer un CSV         |
| `.mode csv`                 | Format CSV              |


## Exécuter une requête à partir d'un fichier texte `commands.txt`

```text
.mode column
.header on
.nullvalue NULL

SELECT album_id, titre
FROM albums
ORDER BY titre
LIMIT 10;
```

## CONCAT_WS

```sql
SELECT employe_id, CONCAT_WS(' ', prenom, nom) FullName FROM employes;
```

### Résultat:
```text
╭────────────┬──────────────────╮
│ employe_id │     FullName     │
╞════════════╪══════════════════╡
│          1 │ Andrew Adams     │
│          2 │ Nancy Edwards    │
│          3 │ Jane Peacock     │
│          4 │ Margaret Park    │
│          5 │ Steve Johnson    │
│          6 │ Michael Mitchell │
│          7 │ Robert King      │
│          8 │ Laura Callahan   │
╰────────────┴──────────────────╯
```

## Générer un fichier csv
### Sous WSL:

```sql
.mode list
.separator ';'
.once employes.csv
SELECT employe_id, prenom || ' ' || nom AS FullName FROM employes;
.shell explorer.exe "$(wslpath -w /mnt/c/sqlite/db/employes.csv)"
```

### Sous Linux

```sql
.headers on
.mode csv
.once /mnt/c/sqlite/db/employes.csv
SELECT employe_id, prenom || ' ' || nom AS FullName FROM employes;
.shell libreoffice --calc /mnt/c/sqlite/db/employes.csv &
```
```bash
xdg-mime default libreoffice-calc.desktop text/csv
```

## ORDER BY

```sql
.mode column
.header on
.nullvalue NULL

SELECT
  nom,
  duree_ms,
  album_id
FROM
  pistes
ORDER BY
  album_id ASC
  LIMIT 10;

                    nom                    duree_ms  album_id
---------------------------------------  --------  --------
For Those About To Rock (We Salute You)    343719         1
Put The Finger On You                      205662         1
Let's Get It Up                            233926         1
Inject The Venom                           210834         1
Snowballed                                 203102         1
Evil Walks                                 263497         1
C.O.D.                                     199836         1
Breaking The Rules                         263288         1
Night Of The Long Knives                   205688         1
Spellbound                                 270863         1
  ```

 ## SELECT DISTINCT

 ```sql
 .mode column
 .header on
 .mode column
 SELECT DISTINCT societe from clients ORDER BY societe LIMIT 20;

                    societe
------------------------------------------------

Apple Inc.
Banco do Brasil S.A.
Embraer - Empresa Brasileira de Aeronáutica S.A.
Google Inc.
JetBrains s.r.o.
Microsoft Corporation
Riotur
Rogers Canada
Telus
Woodstock Discos
```

## Exemple avec AND

```sql
 .mode column
 .header on
 .mode column
SELECT
  adresse_facturation,
  ville_facturation,
  Total
FROM
  factures
WHERE
  ville_facturation = 'New York'
  AND Total > 5
ORDER BY
  Total;

adresse_facturation  ville_facturation  total
-------------------  -----------------  -----
627 Broadway         New York            5.94
627 Broadway         New York            8.91
627 Broadway         New York           13.86
```

## En combinant AND et OR

```sql
.mode column
 .header on
 .mode column

 SELECT
   adresse_facturation,
  ville_facturation,
  Total
FROM
  factures
WHERE
  Total > 5 AND
  (ville_facturation = 'New York' OR ville_facturation = 'Chicago')
ORDER BY
  Total;

  adresse_facturation   ville_facturation  total
---------------------  -----------------  -----
627 Broadway           New York            5.94
162 E Superior Street  Chicago             5.94
162 E Superior Street  Chicago             7.96
162 E Superior Street  Chicago             8.91
627 Broadway           New York            8.91
627 Broadway           New York           13.86
162 E Superior Street  Chicago            15.86
```

[SQLite INNER JOIN](https://www.sqlitetutorial.net/sqlite-inner-join/)
