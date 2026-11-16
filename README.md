# Projet de gestion des urgences

## Notre projet

Pour notre projet de Python en L2, on a choisi de faire une application qui simule l'organisation des patients aux urgences.

L'idée est de pouvoir enregistrer un patient, créer un passage lorsqu'il arrive, lui faire remplir un petit questionnaire et lui attribuer une priorité fictive. Ensuite, on veut gérer la file d'attente, les consultations et afficher quelques statistiques.

On prévoit d'utiliser :
- Python pour le fonctionnement du programme ;
- Tkinter pour l'interface graphique ;
- SQLite pour enregistrer les informations ;
- JSON pour les questions du questionnaire.

Toutes les données utilisées seront fictives : c'est un projet de cours, pas un logiciel médical.

## Utilisation

Le programme n'est pas encore développé. Cette partie sera complétée quand on aura une première version qui fonctionne, avec les étapes d'installation et les commandes pour lancer l'application.

On ajoutera aussi les dépendances du projet dans un fichier `pyproject.toml` pour faciliter son installation.

## Membres du groupe et répartition

On est quatre dans le groupe. Voici la répartition prévue pour le moment :

| Membre | Nom et prénom | Partie prévue |
| --- | --- | --- |
| 1 | À compléter | Patients, passages et symptômes |
| 2 | À compléter | Questionnaire, réponses et priorités fictives |
| 3 | À compléter | File d'attente, box et consultations |
| 4 | À compléter | Tableau de bord, recherches, statistiques et export CSV |

Chaque membre travaillera sur la logique Python, une partie de l'interface Tkinter, les accès à SQLite et les tests de son module. On précisera les contributions réellement faites par chacun au fur et à mesure.

## Organisation du travail

On va développer nos parties séparément sur GitHub, puis les regrouper dans une branche `develop` pour faire les tests ensemble. Une fois que tout fonctionne, on pourra intégrer la version stable dans `main`.

Le code sera organisé en plusieurs modules et sous-modules. Les fichiers SQL, JSON, les données fictives et les tests seront ajoutés progressivement et expliqués ici.

## Avancement

Pour l'instant, on prépare le dépôt et l'organisation du groupe. Les fonctionnalités seront ajoutées au fur et à mesure du développement.
