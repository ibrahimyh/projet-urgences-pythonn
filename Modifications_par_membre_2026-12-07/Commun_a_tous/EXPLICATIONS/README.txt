EXPLICATIONS — README.md
==============================================================================

AVANT : Branche feature/ibrahimyh, commit bda91acb2bd295db03c48a9fb23d5c878bca6564, fichier README.md.
APRES : copie exacte de projet final/README.md.
Les numéros de ligne désignent les copies AVANT et APRES de ce dossier.

ATTRIBUTION
Configuration/documentation initiale publiée dans la branche d'Ibrahim, mise à jour pour la version commune.

BUT
Présenter la version commune actuelle, l'attribution des parties, les chemins des fichiers et ce qui reste à faire.

CHEMIN
README.md → README.md
Un déplacement n'est pas une nouvelle fonction. Un changement d'import sert à retrouver le bon fichier.

PASSAGES AVANT / APRES AVEC NUMEROS

Bloc 1
AVANT :
    4 | 
    5 | Pour notre projet de Python en L2, on a choisi de faire une application qui simule l'organisation des patients aux urgences.
    6 | 
-   7 | L'idée est de pouvoir enregistrer un patient, créer un passage lorsqu'il arrive, lui faire remplir un petit questionnaire et lui attribuer une priorité fictive. Ensuite, on veut gérer la file d'attente, les consultations et afficher quelques statistiques.
    8 | 
    9 | Toutes les données utilisées sont fictives. C'est un projet de cours, pas un logiciel médical.
   10 | 
APRES :
    4 | 
    5 | Pour notre projet de Python en L2, on a choisi de faire une application qui simule l'organisation des patients aux urgences.
    6 | 
+   7 | On peut enregistrer un patient, créer son passage, remplir un questionnaire et lui attribuer une priorité fictive. La file d'attente permet ensuite de prendre en charge le passage dans un box et de terminer sa consultation. Le tableau de bord et les statistiques lisent les informations enregistrées.
    8 | 
    9 | Toutes les données utilisées sont fictives. C'est un projet de cours, pas un logiciel médical.
   10 | 

Bloc 2
AVANT :
   12 | 
   13 | | Membre | Partie |
   14 | | --- | --- |
-  15 | | Dihia | Patients, passages et symptômes |
   16 | | Imene | Questionnaire, réponses, évaluations et priorités fictives |
   17 | | Ibrahim | File d'attente, boxes et consultations |
-  18 | | Nassim | Tableau de bord, recherches, statistiques et export CSV |
   19 | 
-  20 | ## Avancement au 3 décembre 2026
   21 | 
-  22 | Les quatre parties ont avancé. On a commencé à reprendre les mêmes fichiers et la même interface, mais le parcours complet reste à assembler et à vérifier. L'archive garde un dossier par partie pour pouvoir retrouver le travail de chacun.
   23 | 
   24 | ### Patients, passages et symptômes
   25 | 
APRES :
   12 | 
   13 | | Membre | Partie |
   14 | | --- | --- |
+  15 | | Dihia | Patients, passages, symptômes et gestion des utilisateurs |
   16 | | Imene | Questionnaire, réponses, évaluations et priorités fictives |
   17 | | Ibrahim | File d'attente, boxes et consultations |
+  18 | | Nassim | Tableau de bord et statistiques |
   19 | 
+  20 | ## Avancement au 7 décembre 2026
   21 | 
+  22 | Les dernières versions publiées des quatre parties sont réunies dans cette version locale. Le questionnaire et l’historique des évaluations sont ceux d’Imene ; le tableau de bord est la nouvelle version de Nassim. La fenêtre principale reprend la connexion et les profils de Dihia, avec les pages des patients, de la file d’attente, des boxes et des statistiques. Le questionnaire s’ouvre depuis la création d’un passage ou son historique.
+  23 | 
+  24 | Les fichiers de base restent séparés : `ibrahim/base_donnees.py` pour la partie d’Ibrahim, `dihia/database/database.py` pour les patients et les pages de Dihia/Nassim, et `imene/repositories/database.py` pour le stockage du questionnaire d’Imene. `commun/raccordement.py` leur fournit le même moteur SQLModel et prépare le démarrage commun. La base SQLite `urgences.db` est créée au démarrage, à la racine du projet lorsqu'on lance les sources. Les quatre priorités et quatre boxes sont préparés si nécessaire. La copie locale utilise la base du groupe, qui contient déjà un administrateur et un compte personnel. On se connecte avec ces comptes existants. Les comptes suivants se créent depuis la gestion des utilisateurs.
   25 | 
   26 | ### Patients, passages et symptômes
   27 | 

Bloc 3
AVANT :
   33 | 
   34 | L'association entre les passages et les symptômes reste à finaliser, ainsi que certains tests complémentaires.
   35 | 
-  36 | Une interface avec Tkinter et CustomTkinter a été ajoutée pour les patients. Elle comprend la liste, la recherche, l'ajout, la consultation d'une fiche, la modification et la suppression. Les autres pages reprennent son menu latéral, ses couleurs et ses boutons.
   37 | 
   38 | ### Questionnaire et priorités
   39 | 
-  40 | Le questionnaire charge 13 questions depuis `data/questions.json`. Les réponses donnent un score qui permet d'attribuer une priorité fictive P1, P2, P3 ou P4. Le calcul s'arrête dès que le seuil de P1 est atteint.
   41 | 
-  42 | La sauvegarde a été ajoutée avec des modèles SQLModel pour les priorités, les évaluations et les réponses. La fonction `passer_evaluation` calcule le résultat et enregistre les réponses retenues. On peut ensuite retrouver les évaluations d'un passage, leurs réponses et l'historique des évaluations d'un patient. Plusieurs évaluations peuvent être conservées pour un même passage.
   43 | 
-  44 | Un script initialise les quatre priorités dans la base. Des tests ont aussi été ajoutés pour la sauvegarde, les historiques et le calcul avec arrêt anticipé.
-  45 | 
-  46 | Il reste à faire l'écran du questionnaire et à relier cette partie à la file d'attente dans l'application commune.
   47 | 
   48 | ### File d'attente, boxes et consultations
   49 | 
-  50 | La file classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Elle accepte les priorités sous forme de nombres de 1 à 4 ou de textes comme `P2`. On peut obtenir la liste classée, consulter le prochain passage et retirer un passage. Les doublons et les passages dont le statut n'est pas `EN_ATTENTE` sont refusés à l'ajout.
   51 | 
-  52 | Un box possède un numéro, une disponibilité, une salle et un bâtiment. On peut l'occuper, le libérer, l'enregistrer, le retrouver par numéro et lister les boxes sauvegardés.
   53 | 
-  54 | Une consultation associe un passage à un box. Elle garde les heures de début et de fin, permet de calculer sa durée et met à jour le statut du passage. La consultation, le passage et le box sont sauvegardés ensemble. On peut aussi retrouver une consultation et la reprendre après avoir relancé le programme.
   55 | 
-  56 | Des corrections ont été faites sur la prise en charge : le passage enregistré quitte la file après une sauvegarde réussie, et un échec annule les écritures non validées. Une règle dans SQLite empêche d'enregistrer deux consultations en cours sur le même box. Une seule consultation est prévue par passage.
-  57 | 
-  58 | Pour un passage enregistré, l'appel est `attente.prendre_en_charge(box, session)`, avec le passage et le box chargés dans cette session. Le début est alors déjà sauvegardé. Pour enregistrer la fin, on appelle `terminer()`, puis `enregistrer(session)`.
-  59 | 
-  60 | La première page Tkinter de la file d'attente a été créée dans `ui/pages/file_attente_frame.py`. Pour l'instant, elle contient le fond et le titre. L'affichage des passages, les boutons et l'écran des boxes restent à faire et à brancher dans la fenêtre commune.
   61 | 
   62 | ### Tableau de bord et statistiques
   63 | 
-  64 | Les compteurs donnent les passages par statut, les évaluations par priorité et les boxes libres ou occupés. Ils donnent aussi les consultations en cours ou terminées et le temps d'attente moyen avant le début d'une consultation.
   65 | 
-  66 | L'accueil et les statistiques ont maintenant leurs pages Tkinter et CustomTkinter. Le tableau de bord affiche les compteurs ; la page des statistiques affiche la répartition des évaluations par priorité avec des barres et des couleurs. Les données sont relues toutes les deux secondes.
   67 | 
-  68 | La navigation relie l'accueil, les patients et les statistiques. Les entrées « File d'attente » et « Boxes » ouvrent encore des pages provisoires. Les anciens écrans Textual sont également conservés dans les fichiers.
   69 | 
-  70 | Cette partie reprend déjà les classes de consultation et de box, mais certaines copies diffèrent encore des versions les plus récentes. Ses modèles d'évaluation et de priorité sont provisoires. Il faut les remplacer par les modèles communs. Les recherches avancées et l'export CSV restent à compléter.
   71 | 
-  72 | ## Contenu de l'archive
   73 | 
-  74 | | Dossier | Contenu |
-  75 | | --- | --- |
-  76 | | `membre_1_patients` | Patients, passages, symptômes et interface des patients |
-  77 | | `membre_2_questionnaire` | Questionnaire JSON, calcul, sauvegarde et historiques |
-  78 | | `membre_3_consultations` | File, boxes, consultations et début de la page d'attente |
-  79 | | `membre_4_statistiques` | Tableau de bord, statistiques et navigation Tkinter |
   80 | 
-  81 | Les modèles `Patient` et `Passage` de Dihia sont aussi copiés dans le dossier du questionnaire pour pouvoir l'essayer séparément. Ces deux fichiers sont repris sans modification.
   82 | 
-  83 | Cette archive présente notre avancement. Les dossiers ont encore des configurations et des modèles à réunir. Les fichiers de base de données générés, les environnements virtuels et les fichiers Git ne sont pas inclus.
   84 | 
   85 | ## Ce qu'il reste à faire
   86 | 
-  87 | - Réunir les modèles et utiliser une seule configuration de base de données.
-  88 | - Harmoniser les noms, les dates et les règles entre les modules.
-  89 | - Charger automatiquement les passages en attente et leur priorité pour remplir la file.
-  90 | - Décider quelle évaluation fournit la priorité lorsqu'un passage en possède plusieurs.
-  91 | - Terminer l'interface du questionnaire, de la file d'attente et des boxes.
-  92 | - Brancher le démarrage et la fin des consultations sur les boutons.
-  93 | - Remplacer les modèles provisoires utilisés par les statistiques.
-  94 | - Compléter les recherches avancées et l'export CSV.
-  95 | - Vérifier le parcours complet, la fermeture et la reprise du programme sur la base commune.
   96 | 
   97 | ## Organisation du travail
   98 | 
-  99 | Chacun travaille sur sa branche personnelle. On prévoit de réunir les modules dans `develop` pour les essayer ensemble, puis de garder une version stable dans `main`.
- 100 | 
- 101 | Le README et la répartition des contributions seront mis à jour avec la suite du projet.
APRES :
   35 | 
   36 | L'association entre les passages et les symptômes reste à finaliser, ainsi que certains tests complémentaires.
   37 | 
+  38 | 
+  39 | L'interface permet de rechercher un patient, de consulter et modifier sa fiche, de créer un passage et de retrouver son historique. La suppression d’un patient qui possède déjà des passages est refusée par l’interface, pour conserver cet historique.
+  40 | 
+  41 | La connexion, les profils et la gestion des utilisateurs reprennent également les fichiers de Dihia. Les mots de passe sont hachés avec bcrypt.
   42 | 
   43 | ### Questionnaire et priorités
   44 | 
+  45 | Les 13 questions sont chargées depuis `imene/data/questions.json`. Les fonctions d'Imene calculent le score et enregistrent l'évaluation et les réponses dans la base. Le calcul s'arrête lorsque le seuil de P1 est atteint.
   46 | 
+  47 | L’écran Tkinter d’Imene présente les questions une par une, avec les boutons Précédent, Suivant et Annuler. Il s’ouvre après la création d’un passage. Si le questionnaire a été abandonné, on peut le reprendre depuis l’historique du passage. Les évaluations et leurs réponses sont consultables depuis l’onglet Évaluations de la fiche patient. Un passage qui n’est plus en attente ne peut pas être évalué.
   48 | 
+  49 | Plusieurs évaluations peuvent être conservées pour un passage. La file utilise la plus récente ; en cas de date identique, elle prend celle dont l'identifiant est le plus grand.
   50 | 
   51 | ### File d'attente, boxes et consultations
   52 | 
+  53 | La file d'Ibrahim classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Les passages sans évaluation ne sont pas encore affichés dans cette file.
   54 | 
+  55 | La page de la file permet de choisir un box libre et de prendre en charge le prochain passage. La consultation, le statut du passage et l'occupation du box sont enregistrés ensemble. Le passage quitte la file après une sauvegarde réussie. En cas d'échec, les écritures sont annulées.
   56 | 
+  57 | La page des boxes affiche les disponibilités et les consultations en cours. Le bouton de fin termine la consultation, libère le box et passe le passage au statut `TERMINE`. Les consultations en cours sont retrouvées après avoir fermé et relancé le programme.
   58 | 
+  59 | Une règle SQLite empêche deux consultations en cours dans le même box. Une seule consultation est prévue par passage.
   60 | 
   61 | ### Tableau de bord et statistiques
   62 | 
+  63 | Le nouveau tableau de bord de Nassim affiche les indicateurs sous forme de cartes et de barres. Ses pages utilisent les modèles d’évaluation et de priorité d’Imene. Les définitions provisoires de ces tables ne sont pas reprises.
   64 | 
+  65 | Le tableau de bord présente les passages par statut, les boxes occupés, les consultations en cours ou terminées et l'attente moyenne avant la consultation. La page des statistiques affiche la répartition des évaluations par priorité et relit les données toutes les deux secondes.
   66 | 
+  67 | Les compteurs par priorité comptent les évaluations enregistrées, y compris les anciennes évaluations d'un même passage. Ils ne représentent donc pas uniquement les passages de la file actuelle.
   68 | 
+  69 | ## Organisation des fichiers
   70 | 
+  71 | | Fichier ou dossier | Rôle |
+  72 | | --- | --- |
+  73 | | `main.py` | Seul fichier de lancement : fenêtre principale, connexion et navigation |
+  74 | | `dihia/` | Patients, passages, symptômes, utilisateurs et leurs écrans |
+  75 | | `imene/` | Questionnaire, questions JSON, évaluations, priorités et réponses |
+  76 | | `ibrahim/` | File d'attente, boxes, consultations et leurs écrans |
+  77 | | `nassim/` | Tableau de bord, statistiques, mise en forme et classe de navigation |
+  78 | | `commun/raccordement.py` | Moteur partagé et préparation de la base au démarrage |
+  79 | | `urgences.db` | Base SQLite commune aux quatre parties |
+  80 | | `pyproject.toml` | Dépendances et configuration du projet |
   81 | 
+  82 | Chaque membre retrouve ses modèles, ses fonctions et ses écrans dans son dossier. Les fichiers de connexion de chaque partie sont conservés à l'intérieur de ces dossiers et utilisent la même base. Les pages patients et passages rangées chez Dihia comprennent aussi les ajouts d'Imene pour ouvrir le questionnaire et consulter les évaluations. Nassim utilise également la connexion de `dihia/database/database.py`.
   83 | 
+  84 | Ce rangement change les chemins des imports et l'emplacement des fichiers. Les fonctions de l'application gardent le même fonctionnement.
   85 | 
+  86 | La classe `Navigator` de Nassim, dans `nassim/ui/navigation.py`, est utilisée par le `main.py` pour enregistrer les pages, vérifier leur nom et mémoriser la page sélectionnée. L'affichage reste géré par les fonctions des différentes pages.
+  87 | 
+  88 | Le point de départ est `main.py`. La connexion utilise les comptes déjà créés dans la base du groupe ; aucun nouvel écran de création de compte n’est ajouté au démarrage. La variable d’environnement `URGENCES_DB` permet de choisir une autre base pour les essais. La base du groupe est incluse dans cette copie. L'environnement virtuel et les fichiers Git ne sont pas inclus.
+  89 | 
+  90 | ## Vérifications du raccordement
+  91 | 
+  92 | Le parcours a été vérifié avec les derniers services du groupe, une base temporaire et des données fictives : création d'un compte, d'un patient et de passages, questionnaire, dernière évaluation, classement, prise en charge, réouverture, fin de consultation et statistiques. La suppression d’une évaluation et de ses réponses ainsi que la reprise de la priorité précédente ont aussi été vérifiées. Une erreur de sauvegarde a été provoquée pour vérifier que le passage n'est pas perdu et que le box reste libre.
+  93 | 
+  94 | L'installation a été vérifiée séparément, y compris l'accès au fichier JSON depuis un autre dossier. La page de connexion de Dihia a été ouverte avec les fichiers raccordés. Il reste à faire un essai collectif complet par les boutons, avec les versions installées sur les ordinateurs du groupe.
   95 | 
   96 | ## Ce qu'il reste à faire
   97 | 
+  98 | - Essayer le parcours graphique complet ensemble et corriger les problèmes relevés.
+  99 | - Finaliser l'association entre passages et symptômes.
+ 100 | - Compléter les recherches avancées et l'export CSV prévus pour la partie statistiques.
+ 101 | - Valider ensemble la règle de la dernière évaluation et l'initialisation des quatre boxes.
  102 | 
  103 | ## Organisation du travail
  104 | 
+ 105 | Chacun conserve sa branche personnelle. Cette version locale rassemble les fichiers publiés dans les branches des quatre membres et les adaptations nécessaires au raccordement. Elle reste à relire avec le groupe avant de l'intégrer dans `develop`, puis dans `main` une fois les vérifications terminées.

EXPLICATION DE CHAQUE LIGNE AJOUTEE OU MODIFIEE — APRES
Les lignes de contexte des fichiers communs et de Navigator sont aussi expliquées.
Les lignes vides servent à espacer le texte : elles ne sont pas exécutées.

Ligne APRES 7 — ajoutée/modifiée
    On peut enregistrer un patient, créer son passage, remplir un questionnaire et lui attribuer une priorité fictive. La file d'attente permet ensuite de prendre en charge le passage dans un box et de terminer sa consultation. Le tableau de bord et les statistiques lisent les informations enregistrées.
    Décrit le parcours prévu ou réalisé : patient, passage, questionnaire, priorité, attente et consultation. Les données restent fictives.

Ligne APRES 15 — ajoutée/modifiée
    | Dihia | Patients, passages, symptômes et gestion des utilisateurs |
    Ligne du tableau : Dihia — Patients, passages, symptômes et gestion des utilisateurs. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 18 — ajoutée/modifiée
    | Nassim | Tableau de bord et statistiques |
    Ligne du tableau : Nassim — Tableau de bord et statistiques. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 20 — ajoutée/modifiée
    ## Avancement au 7 décembre 2026
    Titre de documentation : Avancement au 7 décembre 2026. Il organise le README ; il n'exécute aucune action.

Ligne APRES 22 — ajoutée/modifiée
    Les dernières versions publiées des quatre parties sont réunies dans cette version locale. Le questionnaire et l’historique des évaluations sont ceux d’Imene ; le tableau de bord est la nouvelle version de Nassim. La fenêtre principale reprend la connexion et les profils de Dihia, avec les pages des patients, de la file d’attente, des boxes et des statistiques. Le questionnaire s’ouvre depuis la création d’un passage ou son historique.
    Précise les versions réunies et la base partagée, tout en conservant les fichiers de connexion de chaque partie. Les quatre boxes de départ sont un choix provisoire à valider ensemble.

Ligne APRES 24 — ajoutée/modifiée
    Les fichiers de base restent séparés : `ibrahim/base_donnees.py` pour la partie d’Ibrahim, `dihia/database/database.py` pour les patients et les pages de Dihia/Nassim, et `imene/repositories/database.py` pour le stockage du questionnaire d’Imene. `commun/raccordement.py` leur fournit le même moteur SQLModel et prépare le démarrage commun. La base SQLite `urgences.db` est créée au démarrage, à la racine du projet lorsqu'on lance les sources. Les quatre priorités et quatre boxes sont préparés si nécessaire. La copie locale utilise la base du groupe, qui contient déjà un administrateur et un compte personnel. On se connecte avec ces comptes existants. Les comptes suivants se créent depuis la gestion des utilisateurs.
    Précise les versions réunies et la base partagée, tout en conservant les fichiers de connexion de chaque partie. Les quatre boxes de départ sont un choix provisoire à valider ensemble.

Ligne APRES 39 — ajoutée/modifiée
    L'interface permet de rechercher un patient, de consulter et modifier sa fiche, de créer un passage et de retrouver son historique. La suppression d’un patient qui possède déjà des passages est refusée par l’interface, pour conserver cet historique.
    Décrit les fonctions patients et passages de Dihia, les liens vers les évaluations d'Imene et les éléments encore à terminer. Le texte fourni par Ibrahim sur cette partie est conservé.

Ligne APRES 41 — ajoutée/modifiée
    La connexion, les profils et la gestion des utilisateurs reprennent également les fichiers de Dihia. Les mots de passe sont hachés avec bcrypt.
    Décrit les fonctions patients et passages de Dihia, les liens vers les évaluations d'Imene et les éléments encore à terminer. Le texte fourni par Ibrahim sur cette partie est conservé.

Ligne APRES 45 — ajoutée/modifiée
    Les 13 questions sont chargées depuis `imene/data/questions.json`. Les fonctions d'Imene calculent le score et enregistrent l'évaluation et les réponses dans la base. Le calcul s'arrête lorsque le seuil de P1 est atteint.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu.

Ligne APRES 47 — ajoutée/modifiée
    L’écran Tkinter d’Imene présente les questions une par une, avec les boutons Précédent, Suivant et Annuler. Il s’ouvre après la création d’un passage. Si le questionnaire a été abandonné, on peut le reprendre depuis l’historique du passage. Les évaluations et leurs réponses sont consultables depuis l’onglet Évaluations de la fiche patient. Un passage qui n’est plus en attente ne peut pas être évalué.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu.

Ligne APRES 49 — ajoutée/modifiée
    Plusieurs évaluations peuvent être conservées pour un passage. La file utilise la plus récente ; en cas de date identique, elle prend celle dont l'identifiant est le plus grand.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu.

Ligne APRES 53 — ajoutée/modifiée
    La file d'Ibrahim classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Les passages sans évaluation ne sont pas encore affichés dans cette file.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box.

Ligne APRES 55 — ajoutée/modifiée
    La page de la file permet de choisir un box libre et de prendre en charge le prochain passage. La consultation, le statut du passage et l'occupation du box sont enregistrés ensemble. Le passage quitte la file après une sauvegarde réussie. En cas d'échec, les écritures sont annulées.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box.

Ligne APRES 57 — ajoutée/modifiée
    La page des boxes affiche les disponibilités et les consultations en cours. Le bouton de fin termine la consultation, libère le box et passe le passage au statut `TERMINE`. Les consultations en cours sont retrouvées après avoir fermé et relancé le programme.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box.

Ligne APRES 59 — ajoutée/modifiée
    Une règle SQLite empêche deux consultations en cours dans le même box. Une seule consultation est prévue par passage.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box.

Ligne APRES 63 — ajoutée/modifiée
    Le nouveau tableau de bord de Nassim affiche les indicateurs sous forme de cartes et de barres. Ses pages utilisent les modèles d’évaluation et de priorité d’Imene. Les définitions provisoires de ces tables ne sont pas reprises.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file.

Ligne APRES 65 — ajoutée/modifiée
    Le tableau de bord présente les passages par statut, les boxes occupés, les consultations en cours ou terminées et l'attente moyenne avant la consultation. La page des statistiques affiche la répartition des évaluations par priorité et relit les données toutes les deux secondes.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file.

Ligne APRES 67 — ajoutée/modifiée
    Les compteurs par priorité comptent les évaluations enregistrées, y compris les anciennes évaluations d'un même passage. Ils ne représentent donc pas uniquement les passages de la file actuelle.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file.

Ligne APRES 69 — ajoutée/modifiée
    ## Organisation des fichiers
    Titre de documentation : Organisation des fichiers. Il organise le README ; il n'exécute aucune action.

Ligne APRES 71 — ajoutée/modifiée
    | Fichier ou dossier | Rôle |
    Ligne du tableau : Fichier ou dossier — Rôle. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 72 — ajoutée/modifiée
    | --- | --- |
    Sépare les titres des colonnes et le contenu du tableau Markdown.

Ligne APRES 73 — ajoutée/modifiée
    | `main.py` | Seul fichier de lancement : fenêtre principale, connexion et navigation |
    Ligne du tableau : `main.py` — Seul fichier de lancement : fenêtre principale, connexion et navigation. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 74 — ajoutée/modifiée
    | `dihia/` | Patients, passages, symptômes, utilisateurs et leurs écrans |
    Ligne du tableau : `dihia/` — Patients, passages, symptômes, utilisateurs et leurs écrans. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 75 — ajoutée/modifiée
    | `imene/` | Questionnaire, questions JSON, évaluations, priorités et réponses |
    Ligne du tableau : `imene/` — Questionnaire, questions JSON, évaluations, priorités et réponses. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 76 — ajoutée/modifiée
    | `ibrahim/` | File d'attente, boxes, consultations et leurs écrans |
    Ligne du tableau : `ibrahim/` — File d'attente, boxes, consultations et leurs écrans. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 77 — ajoutée/modifiée
    | `nassim/` | Tableau de bord, statistiques, mise en forme et classe de navigation |
    Ligne du tableau : `nassim/` — Tableau de bord, statistiques, mise en forme et classe de navigation. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 78 — ajoutée/modifiée
    | `commun/raccordement.py` | Moteur partagé et préparation de la base au démarrage |
    Ligne du tableau : `commun/raccordement.py` — Moteur partagé et préparation de la base au démarrage. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 79 — ajoutée/modifiée
    | `urgences.db` | Base SQLite commune aux quatre parties |
    Ligne du tableau : `urgences.db` — Base SQLite commune aux quatre parties. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 80 — ajoutée/modifiée
    | `pyproject.toml` | Dépendances et configuration du projet |
    Ligne du tableau : `pyproject.toml` — Dépendances et configuration du projet. Elle précise la répartition ou le rôle de cet élément.

Ligne APRES 82 — ajoutée/modifiée
    Chaque membre retrouve ses modèles, ses fonctions et ses écrans dans son dossier. Les fichiers de connexion de chaque partie sont conservés à l'intérieur de ces dossiers et utilisent la même base. Les pages patients et passages rangées chez Dihia comprennent aussi les ajouts d'Imene pour ouvrir le questionnaire et consulter les évaluations. Nassim utilise également la connexion de `dihia/database/database.py`.
    Précise le rangement par membre et les fichiers communs. Les pages patients/passages comportent des contributions de Dihia et Imene ; Navigator reste la classe de Nassim.

Ligne APRES 84 — ajoutée/modifiée
    Ce rangement change les chemins des imports et l'emplacement des fichiers. Les fonctions de l'application gardent le même fonctionnement.
    Précise le rangement par membre et les fichiers communs. Les pages patients/passages comportent des contributions de Dihia et Imene ; Navigator reste la classe de Nassim.

Ligne APRES 86 — ajoutée/modifiée
    La classe `Navigator` de Nassim, dans `nassim/ui/navigation.py`, est utilisée par le `main.py` pour enregistrer les pages, vérifier leur nom et mémoriser la page sélectionnée. L'affichage reste géré par les fonctions des différentes pages.
    Précise le rangement par membre et les fichiers communs. Les pages patients/passages comportent des contributions de Dihia et Imene ; Navigator reste la classe de Nassim.

Ligne APRES 88 — ajoutée/modifiée
    Le point de départ est `main.py`. La connexion utilise les comptes déjà créés dans la base du groupe ; aucun nouvel écran de création de compte n’est ajouté au démarrage. La variable d’environnement `URGENCES_DB` permet de choisir une autre base pour les essais. La base du groupe est incluse dans cette copie. L'environnement virtuel et les fichiers Git ne sont pas inclus.
    Précise le rangement par membre et les fichiers communs. Les pages patients/passages comportent des contributions de Dihia et Imene ; Navigator reste la classe de Nassim.

Ligne APRES 90 — ajoutée/modifiée
    ## Vérifications du raccordement
    Titre de documentation : Vérifications du raccordement. Il organise le README ; il n'exécute aucune action.

Ligne APRES 92 — ajoutée/modifiée
    Le parcours a été vérifié avec les derniers services du groupe, une base temporaire et des données fictives : création d'un compte, d'un patient et de passages, questionnaire, dernière évaluation, classement, prise en charge, réouverture, fin de consultation et statistiques. La suppression d’une évaluation et de ses réponses ainsi que la reprise de la priorité précédente ont aussi été vérifiées. Une erreur de sauvegarde a été provoquée pour vérifier que le passage n'est pas perdu et que le box reste libre.
    Décrit les vérifications déjà faites sur une base temporaire. Le parcours graphique complet par les boutons reste à vérifier ensemble.

Ligne APRES 94 — ajoutée/modifiée
    L'installation a été vérifiée séparément, y compris l'accès au fichier JSON depuis un autre dossier. La page de connexion de Dihia a été ouverte avec les fichiers raccordés. Il reste à faire un essai collectif complet par les boutons, avec les versions installées sur les ordinateurs du groupe.
    Décrit les vérifications déjà faites sur une base temporaire. Le parcours graphique complet par les boutons reste à vérifier ensemble.

Ligne APRES 98 — ajoutée/modifiée
    - Essayer le parcours graphique complet ensemble et corriger les problèmes relevés.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande.

Ligne APRES 99 — ajoutée/modifiée
    - Finaliser l'association entre passages et symptômes.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande.

Ligne APRES 100 — ajoutée/modifiée
    - Compléter les recherches avancées et l'export CSV prévus pour la partie statistiques.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande.

Ligne APRES 101 — ajoutée/modifiée
    - Valider ensemble la règle de la dernière évaluation et l'initialisation des quatre boxes.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande.

Ligne APRES 105 — ajoutée/modifiée
    Chacun conserve sa branche personnelle. Cette version locale rassemble les fichiers publiés dans les branches des quatre membres et les adaptations nécessaires au raccordement. Elle reste à relire avec le groupe avant de l'intégrer dans `develop`, puis dans `main` une fois les vérifications terminées.
    Décrit les branches individuelles et l'intégration prévue dans develop puis main. Cette documentation locale ne réalise aucun commit ni push.

EXPLICATION DES LIGNES RETIREES OU REMPLACEES — AVANT

Ligne AVANT 7
    L'idée est de pouvoir enregistrer un patient, créer un passage lorsqu'il arrive, lui faire remplir un petit questionnaire et lui attribuer une priorité fictive. Ensuite, on veut gérer la file d'attente, les consultations et afficher quelques statistiques.
    Décrit le parcours prévu ou réalisé : patient, passage, questionnaire, priorité, attente et consultation. Les données restent fictives. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 15
    | Dihia | Patients, passages et symptômes |
    Ligne du tableau : Dihia — Patients, passages et symptômes. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 18
    | Nassim | Tableau de bord, recherches, statistiques et export CSV |
    Ligne du tableau : Nassim — Tableau de bord, recherches, statistiques et export CSV. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 20
    ## Avancement au 3 décembre 2026
    Titre de documentation : Avancement au 3 décembre 2026. Il organise le README ; il n'exécute aucune action. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 22
    Les quatre parties ont avancé. On a commencé à reprendre les mêmes fichiers et la même interface, mais le parcours complet reste à assembler et à vérifier. L'archive garde un dossier par partie pour pouvoir retrouver le travail de chacun.
    Texte descriptif de la section « Avancement au 3 décembre 2026 ». Les versions AVANT et APRES permettent de lire la formulation exacte conservée ou remplacée. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 36
    Une interface avec Tkinter et CustomTkinter a été ajoutée pour les patients. Elle comprend la liste, la recherche, l'ajout, la consultation d'une fiche, la modification et la suppression. Les autres pages reprennent son menu latéral, ses couleurs et ses boutons.
    Décrit les fonctions patients et passages de Dihia, les liens vers les évaluations d'Imene et les éléments encore à terminer. Le texte fourni par Ibrahim sur cette partie est conservé. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 40
    Le questionnaire charge 13 questions depuis `data/questions.json`. Les réponses donnent un score qui permet d'attribuer une priorité fictive P1, P2, P3 ou P4. Le calcul s'arrête dès que le seuil de P1 est atteint.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 42
    La sauvegarde a été ajoutée avec des modèles SQLModel pour les priorités, les évaluations et les réponses. La fonction `passer_evaluation` calcule le résultat et enregistre les réponses retenues. On peut ensuite retrouver les évaluations d'un passage, leurs réponses et l'historique des évaluations d'un patient. Plusieurs évaluations peuvent être conservées pour un même passage.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 44
    Un script initialise les quatre priorités dans la base. Des tests ont aussi été ajoutés pour la sauvegarde, les historiques et le calcul avec arrêt anticipé.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 46
    Il reste à faire l'écran du questionnaire et à relier cette partie à la file d'attente dans l'application commune.
    Décrit le vrai questionnaire d'Imene et son enregistrement. La dernière évaluation sert à la file ; un passage non évalué en est exclu. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 50
    La file classe les passages par priorité, puis par date et heure d'arrivée. Si tout est égal, elle conserve l'ordre d'ajout. Elle accepte les priorités sous forme de nombres de 1 à 4 ou de textes comme `P2`. On peut obtenir la liste classée, consulter le prochain passage et retirer un passage. Les doublons et les passages dont le statut n'est pas `EN_ATTENTE` sont refusés à l'ajout.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 52
    Un box possède un numéro, une disponibilité, une salle et un bâtiment. On peut l'occuper, le libérer, l'enregistrer, le retrouver par numéro et lister les boxes sauvegardés.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 54
    Une consultation associe un passage à un box. Elle garde les heures de début et de fin, permet de calculer sa durée et met à jour le statut du passage. La consultation, le passage et le box sont sauvegardés ensemble. On peut aussi retrouver une consultation et la reprendre après avoir relancé le programme.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 56
    Des corrections ont été faites sur la prise en charge : le passage enregistré quitte la file après une sauvegarde réussie, et un échec annule les écritures non validées. Une règle dans SQLite empêche d'enregistrer deux consultations en cours sur le même box. Une seule consultation est prévue par passage.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 58
    Pour un passage enregistré, l'appel est `attente.prendre_en_charge(box, session)`, avec le passage et le box chargés dans cette session. Le début est alors déjà sauvegardé. Pour enregistrer la fin, on appelle `terminer()`, puis `enregistrer(session)`.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 60
    La première page Tkinter de la file d'attente a été créée dans `ui/pages/file_attente_frame.py`. Pour l'instant, elle contient le fond et le titre. L'affichage des passages, les boutons et l'écran des boxes restent à faire et à brancher dans la fenêtre commune.
    Explique les fonctions d'Ibrahim : classement, prise en charge, sauvegarde commune et fin de consultation avec libération du box. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 64
    Les compteurs donnent les passages par statut, les évaluations par priorité et les boxes libres ou occupés. Ils donnent aussi les consultations en cours ou terminées et le temps d'attente moyen avant le début d'une consultation.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 66
    L'accueil et les statistiques ont maintenant leurs pages Tkinter et CustomTkinter. Le tableau de bord affiche les compteurs ; la page des statistiques affiche la répartition des évaluations par priorité avec des barres et des couleurs. Les données sont relues toutes les deux secondes.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 68
    La navigation relie l'accueil, les patients et les statistiques. Les entrées « File d'attente » et « Boxes » ouvrent encore des pages provisoires. Les anciens écrans Textual sont également conservés dans les fichiers.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 70
    Cette partie reprend déjà les classes de consultation et de box, mais certaines copies diffèrent encore des versions les plus récentes. Ses modèles d'évaluation et de priorité sont provisoires. Il faut les remplacer par les modèles communs. Les recherches avancées et l'export CSV restent à compléter.
    Attribue les pages et calculs à Nassim. Les compteurs par priorité comptent les évaluations, y compris les anciennes, et ne sont donc pas le nombre actuel de passages dans la file. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 72
    ## Contenu de l'archive
    Titre de documentation : Contenu de l'archive. Il organise le README ; il n'exécute aucune action. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 74
    | Dossier | Contenu |
    Ligne du tableau : Dossier — Contenu. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 75
    | --- | --- |
    Sépare les titres des colonnes et le contenu du tableau Markdown. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 76
    | `membre_1_patients` | Patients, passages, symptômes et interface des patients |
    Ligne du tableau : `membre_1_patients` — Patients, passages, symptômes et interface des patients. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 77
    | `membre_2_questionnaire` | Questionnaire JSON, calcul, sauvegarde et historiques |
    Ligne du tableau : `membre_2_questionnaire` — Questionnaire JSON, calcul, sauvegarde et historiques. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 78
    | `membre_3_consultations` | File, boxes, consultations et début de la page d'attente |
    Ligne du tableau : `membre_3_consultations` — File, boxes, consultations et début de la page d'attente. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 79
    | `membre_4_statistiques` | Tableau de bord, statistiques et navigation Tkinter |
    Ligne du tableau : `membre_4_statistiques` — Tableau de bord, statistiques et navigation Tkinter. Elle précise la répartition ou le rôle de cet élément. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 81
    Les modèles `Patient` et `Passage` de Dihia sont aussi copiés dans le dossier du questionnaire pour pouvoir l'essayer séparément. Ces deux fichiers sont repris sans modification.
    Texte descriptif de la section « Contenu de l'archive ». Les versions AVANT et APRES permettent de lire la formulation exacte conservée ou remplacée. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 83
    Cette archive présente notre avancement. Les dossiers ont encore des configurations et des modèles à réunir. Les fichiers de base de données générés, les environnements virtuels et les fichiers Git ne sont pas inclus.
    Texte descriptif de la section « Contenu de l'archive ». Les versions AVANT et APRES permettent de lire la formulation exacte conservée ou remplacée. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 87
    - Réunir les modèles et utiliser une seule configuration de base de données.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 88
    - Harmoniser les noms, les dates et les règles entre les modules.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 89
    - Charger automatiquement les passages en attente et leur priorité pour remplir la file.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 90
    - Décider quelle évaluation fournit la priorité lorsqu'un passage en possède plusieurs.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 91
    - Terminer l'interface du questionnaire, de la file d'attente et des boxes.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 92
    - Brancher le démarrage et la fin des consultations sur les boutons.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 93
    - Remplacer les modèles provisoires utilisés par les statistiques.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 94
    - Compléter les recherches avancées et l'export CSV.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 95
    - Vérifier le parcours complet, la fermeture et la reprise du programme sur la base commune.
    Ajoute ce point à la liste de la section « Ce qu'il reste à faire ». Il décrit un outil, une tâche ou une vérification ; il ne lance aucune commande. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 99
    Chacun travaille sur sa branche personnelle. On prévoit de réunir les modules dans `develop` pour les essayer ensemble, puis de garder une version stable dans `main`.
    Décrit les branches individuelles et l'intégration prévue dans develop puis main. Cette documentation locale ne réalise aucun commit ni push. Cette formulation est remplacée par la présentation de la version commune.

Ligne AVANT 101
    Le README et la répartition des contributions seront mis à jour avec la suite du projet.
    Décrit les branches individuelles et l'intégration prévue dans develop puis main. Cette documentation locale ne réalise aucun commit ni push. Cette formulation est remplacée par la présentation de la version commune.
