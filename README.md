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

## Avancement au 3 décembre 2026

Les quatre parties ont avancé. On a commencé à reprendre les mêmes fichiers et la même interface, mais le parcours complet reste à assembler et à vérifier. L'archive garde un dossier par partie pour pouvoir retrouver le travail de chacun.

### Patients, passages et symptômes

Les classes `Patient`, `Passage` et `Symptome` ont été développées. Les fonctionnalités réalisées permettent de créer des patients et de les enregistrer dans la base de données SQLite, ainsi que de créer des passages associés aux patients.

La gestion des symptômes permet également d'ajouter et de consulter les symptômes enregistrés dans la base de données.

Un fichier de test `patient_test.py` a été créé afin de vérifier le fonctionnement de ces opérations, notamment l'ajout des patients, la création des passages et l'ajout des symptômes.

Les passages disposent également de statuts permettant de suivre leur évolution : `EN_ATTENTE`, `EN_CONSULTATION` et `TERMINE`.

L'association entre les passages et les symptômes reste à finaliser, ainsi que certains tests complémentaires.

Une interface avec Tkinter et CustomTkinter a été ajoutée pour les patients. Elle comprend la liste, la recherche, l'ajout, la consultation d'une fiche, la modification et la suppression. Les autres pages reprennent son menu latéral, ses couleurs et ses boutons.

### Questionnaire et priorités

Le questionnaire charge 13 questions depuis `data/questions.json`. Les réponses donnent un score qui permet d'attribuer une priorité fictive P1, P2, P3 ou P4. Le calcul s'arrête dès que le seuil de P1 est atteint.

La sauvegarde a été ajoutée avec des modèles SQLModel pour les priorités, les évaluations et les réponses. La fonction `passer_evaluation` calcule le résultat et enregistre les réponses retenues. On peut ensuite retrouver les évaluations d'un passage, leurs réponses et l'historique des évaluations d'un patient. Plusieurs évaluations peuvent être conservées pour un même passage.

Un script initialise les quatre priorités dans la base. Des tests ont aussi été ajoutés pour la sauvegarde, les historiques et le calcul avec arrêt anticipé.

Il reste à faire l'écran du questionnaire et à relier cette partie à la file d'attente dans l'application commune.

### File d'attente, boxes et consultations

La file classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Elle accepte les priorités sous forme de nombres de 1 à 4 ou de textes comme `P2`. On peut obtenir la liste classée, consulter le prochain passage et retirer un passage. Les doublons et les passages dont le statut n'est pas `EN_ATTENTE` sont refusés à l'ajout.

Un box possède un numéro, une disponibilité, une salle et un bâtiment. On peut l'occuper, le libérer, l'enregistrer, le retrouver par numéro et lister les boxes sauvegardés.

Une consultation associe un passage à un box. Elle garde les heures de début et de fin, permet de calculer sa durée et met à jour le statut du passage. La consultation, le passage et le box sont sauvegardés ensemble. On peut aussi retrouver une consultation et la reprendre après avoir relancé le programme.

Des corrections ont été faites sur la prise en charge : le passage enregistré quitte la file après une sauvegarde réussie, et un échec annule les écritures non validées. Une règle dans SQLite empêche d'enregistrer deux consultations en cours sur le même box. Une seule consultation est prévue par passage.

Pour un passage enregistré, l'appel est `attente.prendre_en_charge(box, session)`, avec le passage et le box chargés dans cette session. Le début est alors déjà sauvegardé. Pour enregistrer la fin, on appelle `terminer()`, puis `enregistrer(session)`.

La première page Tkinter de la file d'attente a été créée dans `ui/pages/file_attente_frame.py`. Pour l'instant, elle contient le fond et le titre. L'affichage des passages, les boutons et l'écran des boxes restent à faire et à brancher dans la fenêtre commune.

### Tableau de bord et statistiques

Les compteurs donnent les passages par statut, les évaluations par priorité et les boxes libres ou occupés. Ils donnent aussi les consultations en cours ou terminées et le temps d'attente moyen avant le début d'une consultation.

L'accueil et les statistiques ont maintenant leurs pages Tkinter et CustomTkinter. Le tableau de bord affiche les compteurs ; la page des statistiques affiche la répartition des évaluations par priorité avec des barres et des couleurs. Les données sont relues toutes les deux secondes.

La navigation relie l'accueil, les patients et les statistiques. Les entrées « File d'attente » et « Boxes » ouvrent encore des pages provisoires. Les anciens écrans Textual sont également conservés dans les fichiers.

Cette partie reprend déjà les classes de consultation et de box, mais certaines copies diffèrent encore des versions les plus récentes. Ses modèles d'évaluation et de priorité sont provisoires. Il faut les remplacer par les modèles communs. Les recherches avancées et l'export CSV restent à compléter.

## Contenu de l'archive

| Dossier | Contenu |
| --- | --- |
| `membre_1_patients` | Patients, passages, symptômes et interface des patients |
| `membre_2_questionnaire` | Questionnaire JSON, calcul, sauvegarde et historiques |
| `membre_3_consultations` | File, boxes, consultations et début de la page d'attente |
| `membre_4_statistiques` | Tableau de bord, statistiques et navigation Tkinter |

Les modèles `Patient` et `Passage` de Dihia sont aussi copiés dans le dossier du questionnaire pour pouvoir l'essayer séparément. Ces deux fichiers sont repris sans modification.

Cette archive présente notre avancement. Les dossiers ont encore des configurations et des modèles à réunir. Les fichiers de base de données générés, les environnements virtuels et les fichiers Git ne sont pas inclus.

## Ce qu'il reste à faire

- Réunir les modèles et utiliser une seule configuration de base de données.
- Harmoniser les noms, les dates et les règles entre les modules.
- Charger automatiquement les passages en attente et leur priorité pour remplir la file.
- Décider quelle évaluation fournit la priorité lorsqu'un passage en possède plusieurs.
- Terminer l'interface du questionnaire, de la file d'attente et des boxes.
- Brancher le démarrage et la fin des consultations sur les boutons.
- Remplacer les modèles provisoires utilisés par les statistiques.
- Compléter les recherches avancées et l'export CSV.
- Vérifier le parcours complet, la fermeture et la reprise du programme sur la base commune.

## Organisation du travail

Chacun travaille sur sa branche personnelle. On prévoit de réunir les modules dans `develop` pour les essayer ensemble, puis de garder une version stable dans `main`.

Le README et la répartition des contributions seront mis à jour avec la suite du projet.
