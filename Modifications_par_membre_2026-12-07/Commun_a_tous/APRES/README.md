# Projet de gestion des urgences

## Notre projet

Pour notre projet de Python en L2, on a choisi de faire une application qui simule l'organisation des patients aux urgences.

On peut enregistrer un patient, créer son passage, remplir un questionnaire et lui attribuer une priorité fictive. La file d'attente permet ensuite de prendre en charge le passage dans un box et de terminer sa consultation. Le tableau de bord et les statistiques lisent les informations enregistrées.

Toutes les données utilisées sont fictives. C'est un projet de cours, pas un logiciel médical.

## Membres du groupe et répartition

| Membre | Partie |
| --- | --- |
| Dihia | Patients, passages, symptômes et gestion des utilisateurs |
| Imene | Questionnaire, réponses, évaluations et priorités fictives |
| Ibrahim | File d'attente, boxes et consultations |
| Nassim | Tableau de bord et statistiques |

## Avancement au 7 décembre 2026

Les dernières versions publiées des quatre parties sont réunies dans cette version locale. Le questionnaire et l’historique des évaluations sont ceux d’Imene ; le tableau de bord est la nouvelle version de Nassim. La fenêtre principale reprend la connexion et les profils de Dihia, avec les pages des patients, de la file d’attente, des boxes et des statistiques. Le questionnaire s’ouvre depuis la création d’un passage ou son historique.

Les fichiers de base restent séparés : `ibrahim/base_donnees.py` pour la partie d’Ibrahim, `dihia/database/database.py` pour les patients et les pages de Dihia/Nassim, et `imene/repositories/database.py` pour le stockage du questionnaire d’Imene. `commun/raccordement.py` leur fournit le même moteur SQLModel et prépare le démarrage commun. La base SQLite `urgences.db` est créée au démarrage, à la racine du projet lorsqu'on lance les sources. Les quatre priorités et quatre boxes sont préparés si nécessaire. La copie locale utilise la base du groupe, qui contient déjà un administrateur et un compte personnel. On se connecte avec ces comptes existants. Les comptes suivants se créent depuis la gestion des utilisateurs.

### Patients, passages et symptômes

Les classes `Patient`, `Passage` et `Symptome` ont été développées. Les fonctionnalités réalisées permettent de créer des patients et de les enregistrer dans la base de données SQLite, ainsi que de créer des passages associés aux patients.

La gestion des symptômes permet également d'ajouter et de consulter les symptômes enregistrés dans la base de données.

Un fichier de test `patient_test.py` a été créé afin de vérifier le fonctionnement de ces opérations, notamment l'ajout des patients, la création des passages et l'ajout des symptômes.

Les passages disposent également de statuts permettant de suivre leur évolution : `EN_ATTENTE`, `EN_CONSULTATION` et `TERMINE`.

L'association entre les passages et les symptômes reste à finaliser, ainsi que certains tests complémentaires.


L'interface permet de rechercher un patient, de consulter et modifier sa fiche, de créer un passage et de retrouver son historique. La suppression d’un patient qui possède déjà des passages est refusée par l’interface, pour conserver cet historique.

La connexion, les profils et la gestion des utilisateurs reprennent également les fichiers de Dihia. Les mots de passe sont hachés avec bcrypt.

### Questionnaire et priorités

Les 13 questions sont chargées depuis `imene/data/questions.json`. Les fonctions d'Imene calculent le score et enregistrent l'évaluation et les réponses dans la base. Le calcul s'arrête lorsque le seuil de P1 est atteint.

L’écran Tkinter d’Imene présente les questions une par une, avec les boutons Précédent, Suivant et Annuler. Il s’ouvre après la création d’un passage. Si le questionnaire a été abandonné, on peut le reprendre depuis l’historique du passage. Les évaluations et leurs réponses sont consultables depuis l’onglet Évaluations de la fiche patient. Un passage qui n’est plus en attente ne peut pas être évalué.

Plusieurs évaluations peuvent être conservées pour un passage. La file utilise la plus récente ; en cas de date identique, elle prend celle dont l'identifiant est le plus grand.

### File d'attente, boxes et consultations

La file d'Ibrahim classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Les passages sans évaluation ne sont pas encore affichés dans cette file.

La page de la file permet de choisir un box libre et de prendre en charge le prochain passage. La consultation, le statut du passage et l'occupation du box sont enregistrés ensemble. Le passage quitte la file après une sauvegarde réussie. En cas d'échec, les écritures sont annulées.

La page des boxes affiche les disponibilités et les consultations en cours. Le bouton de fin termine la consultation, libère le box et passe le passage au statut `TERMINE`. Les consultations en cours sont retrouvées après avoir fermé et relancé le programme.

Une règle SQLite empêche deux consultations en cours dans le même box. Une seule consultation est prévue par passage.

### Tableau de bord et statistiques

Le nouveau tableau de bord de Nassim affiche les indicateurs sous forme de cartes et de barres. Ses pages utilisent les modèles d’évaluation et de priorité d’Imene. Les définitions provisoires de ces tables ne sont pas reprises.

Le tableau de bord présente les passages par statut, les boxes occupés, les consultations en cours ou terminées et l'attente moyenne avant la consultation. La page des statistiques affiche la répartition des évaluations par priorité et relit les données toutes les deux secondes.

Les compteurs par priorité comptent les évaluations enregistrées, y compris les anciennes évaluations d'un même passage. Ils ne représentent donc pas uniquement les passages de la file actuelle.

## Organisation des fichiers

| Fichier ou dossier | Rôle |
| --- | --- |
| `main.py` | Seul fichier de lancement : fenêtre principale, connexion et navigation |
| `dihia/` | Patients, passages, symptômes, utilisateurs et leurs écrans |
| `imene/` | Questionnaire, questions JSON, évaluations, priorités et réponses |
| `ibrahim/` | File d'attente, boxes, consultations et leurs écrans |
| `nassim/` | Tableau de bord, statistiques, mise en forme et classe de navigation |
| `commun/raccordement.py` | Moteur partagé et préparation de la base au démarrage |
| `urgences.db` | Base SQLite commune aux quatre parties |
| `pyproject.toml` | Dépendances et configuration du projet |

Chaque membre retrouve ses modèles, ses fonctions et ses écrans dans son dossier. Les fichiers de connexion de chaque partie sont conservés à l'intérieur de ces dossiers et utilisent la même base. Les pages patients et passages rangées chez Dihia comprennent aussi les ajouts d'Imene pour ouvrir le questionnaire et consulter les évaluations. Nassim utilise également la connexion de `dihia/database/database.py`.

Ce rangement change les chemins des imports et l'emplacement des fichiers. Les fonctions de l'application gardent le même fonctionnement.

La classe `Navigator` de Nassim, dans `nassim/ui/navigation.py`, est utilisée par le `main.py` pour enregistrer les pages, vérifier leur nom et mémoriser la page sélectionnée. L'affichage reste géré par les fonctions des différentes pages.

Le point de départ est `main.py`. La connexion utilise les comptes déjà créés dans la base du groupe ; aucun nouvel écran de création de compte n’est ajouté au démarrage. La variable d’environnement `URGENCES_DB` permet de choisir une autre base pour les essais. La base du groupe est incluse dans cette copie. L'environnement virtuel et les fichiers Git ne sont pas inclus.

## Vérifications du raccordement

Le parcours a été vérifié avec les derniers services du groupe, une base temporaire et des données fictives : création d'un compte, d'un patient et de passages, questionnaire, dernière évaluation, classement, prise en charge, réouverture, fin de consultation et statistiques. La suppression d’une évaluation et de ses réponses ainsi que la reprise de la priorité précédente ont aussi été vérifiées. Une erreur de sauvegarde a été provoquée pour vérifier que le passage n'est pas perdu et que le box reste libre.

L'installation a été vérifiée séparément, y compris l'accès au fichier JSON depuis un autre dossier. La page de connexion de Dihia a été ouverte avec les fichiers raccordés. Il reste à faire un essai collectif complet par les boutons, avec les versions installées sur les ordinateurs du groupe.

## Ce qu'il reste à faire

- Essayer le parcours graphique complet ensemble et corriger les problèmes relevés.
- Finaliser l'association entre passages et symptômes.
- Compléter les recherches avancées et l'export CSV prévus pour la partie statistiques.
- Valider ensemble la règle de la dernière évaluation et l'initialisation des quatre boxes.

## Organisation du travail

Chacun conserve sa branche personnelle. Cette version locale rassemble les fichiers publiés dans les branches des quatre membres et les adaptations nécessaires au raccordement. Elle reste à relire avec le groupe avant de l'intégrer dans `develop`, puis dans `main` une fois les vérifications terminées.
