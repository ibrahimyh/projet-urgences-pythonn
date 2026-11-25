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

## Avancement 

Les premières fonctionnalités sont développées dans nos parties respectives. Il reste à les raccorder pour avoir une application complète. Les derniers ajouts de sauvegarde des boxes et le modèle de sauvegarde des consultations sont encore dans la version locale de travail d'Ibrahim.

### Patients et passages

Les classes Patient, Passage et Symptome sont présentes. Le code permet de gérer les patients, de créer et modifier leurs passages, de retrouver un historique et de gérer les symptômes. Cette partie utilise SQLModel avec une base SQLite.

Les statuts prévus dans le code des passages sont `EN_ATTENTE`, `EN_CONSULTATION` et `TERMINE`. Le lien entre les passages et leurs symptômes reste à compléter.

### Questionnaire et priorités

Les classes du questionnaire, des questions, des réponses, des évaluations et des priorités sont en cours de développement. Le calcul du score à partir des points des réponses est commencé. L'exécution de cette partie et l'attribution finale des priorités restent à finaliser.

Les niveaux proposés sont P1, P2, P3 et P4. Il faut encore fixer ensemble les règles du score et le format transmis à la file d'attente. Pour le moment, la file reçoit une priorité sous forme d'un entier de 1 à 4, avec 1 en premier.

### File d'attente, boxes et consultations

La file permet d'ajouter et de retirer des passages, d'afficher leur ordre et de récupérer le prochain. Le classement se fait par priorité, puis par date et heure d'arrivée. En cas d'égalité complète, on conserve l'ordre d'ajout. Cette organisation est à valider avec le groupe.

Un box possède un numéro et une disponibilité, représentée par `libre`. On peut l'occuper, le libérer et chercher le premier box disponible dans une liste.

Une consultation associe un passage à un box. Elle peut démarrer si le box est libre, puis se terminer et libérer le box. Les heures de début et de fin sont enregistrées dans l'objet et permettent de calculer la durée. Lors d'une prise en charge, le passage sort de la file seulement après un démarrage réussi.

Dans la version locale, les boxes peuvent être enregistrés et relus avec SQLModel. Le modèle de sauvegarde des consultations est préparé avec une seule consultation possible par passage, comme dans l'UML initial. Son raccordement aux passages et au déroulement des consultations reste à faire.

### Statistiques

Les informations nécessaires aux compteurs par statut et par priorité, ainsi qu'au suivi des boxes et des consultations, sont en cours de coordination. Le code de statistiques reste à partager et à intégrer avec les autres parties.

## Technologies

On utilise Python, SQLite et SQLModel pour la logique et l'enregistrement des données. La file prioritaire utilise `heapq` et les dates sont gérées avec `datetime`.

L'interface Tkinter et ttk est prévue à la fin, après accord sur les écrans et les actions. Le questionnaire JSON et l'export CSV font également partie des fonctionnalités prévues.

## Essayer la partie file d'attente et consultations

Les commandes suivantes concernent la version de travail qui contient `pyproject.toml`. Il faut Python 3.11 ou plus récent. Cette partie a été vérifiée avec Python 3.13.

Depuis le dossier du projet, créer et activer un environnement virtuel.

Sur macOS ou Linux, utiliser ces commandes.

```sh
python3 -m venv .venv
source .venv/bin/activate
```

Sur Windows avec PowerShell, utiliser ces commandes.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installer ensuite le projet dans cet environnement.

```sh
python -m pip install .
```

Pour lancer l'exemple avec un passage fictif et deux boxes, utiliser cette commande.

```sh
python exemple.py
```

L'exemple cherche un box libre, démarre la consultation puis la termine. Le résultat s'affiche dans le terminal. Il utilise la file et les consultations en mémoire.

Un premier test de sauvegarde des boxes est aussi présent dans `tests/test_box.py`. Il peut être lancé depuis le dossier du projet.

```sh
python -m unittest discover -s tests -v
```

##  

## Ce qu'il reste à faire

- Mettre en commun les modèles et se mettre d'accord sur les identifiants, les statuts et les priorités.
- Partager la configuration de la base et harmoniser les versions des dépendances.
- Relier le questionnaire à la file d'attente et aux objets Passage.
- Terminer l'enregistrement des consultations et la mise à jour des passages et des boxes dans la base.
- Raccorder les statistiques, les recherches et l'export CSV.
- Construire l'interface graphique commune.
- Vérifier le parcours complet et compléter les instructions d'utilisation.

## Organisation du travail

Chacun développe sa partie sur sa branche personnelle. On prévoit de regrouper les modules dans `develop` pour faire les essais ensemble, puis d'intégrer une version stable dans `main`.

Le README et la répartition des contributions seront mis à jour au fur et à mesure de l'avancement.
