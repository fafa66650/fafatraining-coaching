# FAFATRAINING — Contrôles de la reprise R9

Le cahier des charges intégral demeure ouvert. Les résultats ci-dessous concernent la reprise technique et les contrôles effectivement exécutés.

| Domaine | Résultat et périmètre |
| --- | --- |
| Catalogue | 1 526 mouvements et 651 programmes. Deux ajouts ciblés en Pilates et haltérophilie. Identifiants R9 conservés. Les disciplines devenues accessibles comme filtres ne constituent pas une validation des contenus. |
| Prescriptions | 1 008 interventions sur les cibles ou ateliers historiques, tracées par programme et par bloc dans corrections.csv. Deux cycles Cross training et HYROX ont été reconstruits à l’intérieur de leurs fiches historiques. Les changements éditoriaux ne remplacent pas une revue exhaustive de chaque prescription. |
| Technique | Correction sourcée des deux fiches de pompes au mur, des mollets debout et de l’assis-debout. Les rôles musculaires demeurent qualitatifs. |
| FAFA MOTION | 142 schémas, dont 36 postures statiques, et une séquence de trois photos spécifiques. Le personnage officiel issu des ressources R9 accompagne les fiches. Aucun modèle articulé fidèle fourni ou validé. 1 383 fiches demeurent sans démonstration visuelle spécifique. |
| Chronomètre | Dix formats, signaux selon les capacités du navigateur, réglages mémorisables, export vers le journal, ouverture depuis le mode séance. Les signaux écran verrouillé et la restitution vocale locale dépendent du navigateur. |
| Express, Sur mesure et Performance | Génération de séances courtes, profil et matériel, emploi du temps et priorités d’entraînement, journal et résultats saisis. Les profils avec contraintes nécessitent une adaptation individualisée. |
| Coach et Adhérent | Contrôle d’un accès transmis dans deux contextes Chromium indépendants, affichage de la technique et de l’anatomie. Le code est transmissible et sans révocation distante. |
| Hors ligne | Contrôle navigateur sur serveur HTTP local, simulation indépendante du cache, lecture des catalogues et restauration d’une sauvegarde. Installation sur appareils personnels et publication GitHub Pages non exécutées. |
| Extérieur | Le programme familial de lecture de carte est devenu un relais de motricité, avec conservation des identifiants mouvement et programme. |
| Points ouverts | Vérification documentaire individuelle complète, cohérence des cartes pour toutes les variantes, audit sémantique exhaustif des doublons, couverture réelle de tous les objectifs et publics, contrôle du logo officiel final distinct de l’emblème disponible dans R9. |

## Références fonctionnelles

- Sworkit. Durée totale, échauffement, retour au calme et séances au temps ou aux répétitions. https://help.sworkit.com/en/articles/9600686-how-does-sworkit-s-recommended-timing-work
- SmartWOD Timer. AMRAP, EMOM, Tabata, For Time, signaux et enchaînement. https://smartwod.app/wod-timer
- Round Timer. Une référence identifiée sur l’App Store présente des rounds de combat, des repos et des signaux sonores. L’identité de l’icône dans la capture reste incertaine. https://apps.apple.com/fr/app/round-timer-minuteur-boxe/id6820955863
- adidas Running (Runtastic). Suivi d’entraînement comme référence pour la saisie manuelle de durée, de distance et de dénivelé. https://company.adidas.com/en/media/press-releases/collect-points-with-runtastic-members-of-the-adidas-creators-club-can-now-also-collect-points-through-the-running-and-training-apps
- 7 Minute Workout. Seven de Perigee et d’autres applications aux noms proches illustrent le format court. L’éditeur exact de l’icône reste incertain. https://apps.apple.com/fr/app/seven-7-minutes-dexercice/id650276551
- BetterMe. Planification, séances guidées et suivi de progression. https://betterme.world/product/well-being-coach
- MuscleWiki. Carte musculaire interactive et recherche de mouvements. https://musclewiki.com/fr-fr
- Simple Workout Log. Journal forces et cardio, synthèse et export. https://www.simpleworkoutlog.com/
- Time’Inlive de Chronoweb. Temps de passage et classements d’épreuves en direct. FAFATRAINING retient les temps saisis dans un journal individuel. https://play.google.com/store/apps/details?id=chronoweb.com
- Demicstory. Contenus éditoriaux sportifs avec démonstrations et repères visuels. Une application autonome du même nom n’a pas été confirmée. https://www.youtube.com/channel/UCSl1QODaNXnWWEHJrcO6wDA

## Références techniques

- NHS, exercices de renforcement. https://www.nhs.uk/live-well/exercise/strength-exercises/
- South Tees Hospitals NHS Foundation Trust, variantes de pompes. https://www.southtees.nhs.uk/resources/combined-press-ups/

## Contrôle du 11 décembre 2026

Les deux tableaux CSV recensent individuellement les 1 526 fiches et les 7 088 lignes de prescription ou de consigne. Les identifiants historiques, la concordance index/détails, les références vers les mouvements et la présence d’une cible ont été contrôlés automatiquement. Aucune cible ne manque dans les 7 047 lignes référencées. Le contrôle n’a relevé aucun nombre isolé dans les cibles des mouvements classés en temps ou en distance. Ces résultats portent sur la structure des données. Ils ne valident pas la pertinence sportive de chaque dose.

Cette révision ajoute les favoris de mouvements et de programmes, stockés avec les préférences locales. Le générateur Express limite son choix aux mouvements dont le niveau technique enregistré est compatible avec le niveau choisi.
