## Tutoriel: sqlite

[Sqlite Tutoriel](https://www.sqlitetutorial.net/sqlite-commands/)

## Pour recréer la base, avec le client `sqlite3` :

```bash
sqlite3 cds.db < cds_complet.sql
```

## Sans le client, depuis Python :

```python
import sqlite3
con = sqlite3.connect("cds.db")
con.executescript(open("cds_complet.sql", encoding="utf-8").read())
```


## cds_schema.sql

```sql
PRAGMA foreign_keys = ON;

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
```

## Créer un dépôt Github

```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/fduranddev/sqlite.git
git push -u origin main
```

## Pousser un dépôt existant

```bash
git remote add origin https://github.com/fduranddev/sqlite.git
git branch -M main
git push -u origin main
```