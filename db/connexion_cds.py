#!/usr/bin/env python3
import sqlite3

con = sqlite3.connect("cds.db")
con.execute("PRAGMA foreign_keys = ON")

# Vérification : affiche 1 si les clés étrangères sont bien activées
print("foreign_keys =", con.execute("PRAGMA foreign_keys").fetchone()[0])

con.close()