# Projet de gestion des urgences

## Notre projet

Pour notre projet de Python en L2, on a choisi de faire une application qui simule l'organisation des patients aux urgences.

L'idée est de pouvoir enregistrer un patient, créer un passage lorsqu'il arrive, lui faire remplir un petit questionnaire et lui attribuer une priorité fictive. Ensuite, on veut gérer la file d'attente, les consultations et afficher quelques statistiques.

Toutes les données utilisées sont fictives. C'est un projet de cours, pas un logiciel médical.

## Membres du groupe et répartition

| Membre | Partie |
| --- | --- |
| Dihia | Patients, passages et symptômes |
| Imene | Questionnaire, réponses, évaluations et priorités fictives |
| Ibrahim | File d'attente, boxes et consultations |
| Nassim | Tableau de bord, recherches, statistiques et export CSV |

Cette répartition nous permet de développer chacun une partie. On doit aussi comprendre le fonctionnement des autres modules pour pouvoir les assembler et présenter le projet ensemble.

## Avancement au 26 novembre 2026

Les différentes parties avancent sur nos branches personnelles. Les premiers fichiers de chaque module sont partagés, mais il reste à les réunir et à vérifier le parcours complet. Les derniers ajouts sur la sauvegarde et la reprise des consultations sont encore dans la version locale de travail d'Ibrahim.

### Patients, passages et symptômes

Les classes `Patient`, `Passage` et `Symptome` ont été développées. Les fonctionnalités réalisées permettent de créer des patients et de les enregistrer dans la base de données SQLite, ainsi que de créer des passages associés aux patients.

La gestion des symptômes permet également d'ajouter et de consulter les symptômes enregistrés dans la base de données.

Un fichier de test `patient_test.py` a été créé afin de vérifier le fonctionnement de ces opérations, notamment l'ajout des patients, la création des passages et l'ajout des symptômes.

Les passages disposent également de statuts permettant de suivre leur évolution : `EN_ATTENTE`, `EN_CONSULTATION` et `TERMINE`.

L'association entre les passages et les symptômes reste à finaliser, ainsi que certains tests complémentaires.

### Questionnaire et priorités

Le questionnaire utilise maintenant un fichier `data/questions.json` qui contient 13 questions et les points associés aux réponses. Le fichier `services/triage.py` permet de charger les questions, de vérifier les réponses et de calculer le score.

Le score permet d'attribuer une priorité fictive P1, P2, P3 ou P4. Le calcul s'arrête si le seuil de P1 est atteint. Un script `Tests/test_triage.py` permet d'essayer le chargement, le score et l'attribution de la priorité.

Les classes du questionnaire et des réponses sont présentes. Leur enregistrement dans la base reste à compléter. Le service renvoie la priorité sous forme de texte, comme `"P1"`, alors que la file d'attente utilise pour l'instant un entier de 1 à 4. Ce point reste à raccorder.

### File d'attente, boxes et consultations

La file permet d'ajouter et de retirer des passages, d'afficher leur ordre et de récupérer le prochain. Le classement se fait par priorité, puis par date et heure d'arrivée. En cas d'égalité complète, on conserve l'ordre d'ajout.

Un box possède un numéro et une disponibilité, représentée par `libre`. On peut l'occuper, le libérer et chercher un box disponible. Les boxes peuvent aussi être enregistrés, retrouvés par numéro et listés depuis la base avec SQLModel.

Une consultation associe un passage à un box. Elle démarre si le box est libre, puis peut se terminer et le libérer. Les heures de début et de fin permettent de calculer sa durée. Le passage sort de la file seulement après un démarrage réussi.

Le modèle de sauvegarde des consultations prévoit une seule consultation par passage, comme dans l'UML initial. Les dernières fonctions locales permettent de sauvegarder la consultation avec l'état du box et le statut du passage, puis de reprendre une consultation enregistrée après avoir relancé le programme. Le raccordement a été essayé sur une base temporaire avec les modèles Patient et Passage. Il reste à réunir les fichiers et à utiliser ce parcours dans l'application commune.

### Statistiques

Il contient les compteurs de passages par statut, la répartition des évaluations par priorité et le suivi des boxes libres ou occupés, avec un taux d'occupation.

Un tableau de bord et un écran de statistiques sont préparés avec Textual dans le terminal. Les écrans prévoient une actualisation régulière des données. Des tests sont présents pour les compteurs, la navigation et les couleurs des priorités.

Cette partie utilise encore des modèles provisoires pour Box, Evaluation et Priorite. Il faut les remplacer par les modèles communs au moment de l'intégration. Les recherches avancées, l'export CSV et le suivi détaillé des consultations restent à compléter.

## Technologies

On utilise Python, SQLite et SQLModel pour la logique et l'enregistrement des données. La file prioritaire utilise `heapq`, les dates sont gérées avec `datetime` et les questions sont chargées depuis un fichier JSON.

La partie statistiques comporte un premier affichage avec Textual. Tkinter et ttk avaient été envisagés pour l'interface graphique. Il faut encore se mettre d'accord sur une interface commune et sur la navigation entre les modules.

## ## Ce qu'il reste à faire

- Réunir les modèles et les fichiers dans une organisation commune.
- Harmoniser les identifiants, les statuts et la configuration de la base.
- Relier les priorités `P1` à `P4` du questionnaire au classement de la file.
- Compléter la sauvegarde du questionnaire, des réponses et des évaluations.
- Intégrer les dernières fonctions de sauvegarde et de reprise des consultations.
- Brancher les statistiques sur les modèles communs.
- Compléter les recherches et l'export CSV.
- Choisir et construire l'interface commune.
- Vérifier le parcours complet et compléter les instructions d'utilisation.

## Organisation du travail

Chacun développe sa partie sur sa branche personnelle. On prévoit de regrouper les modules dans `develop` pour faire les essais ensemble, puis d'intégrer une version stable dans `main`.

Le README et la répartition des contributions seront mis à jour au fur et à mesure de l'avancement.
