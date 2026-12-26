# Carnet éditorial informatique — suite

75 brouillons pédagogiques autonomes pour un blog. À relire avant publication. Aucun calendrier ni intégration externe.

## 16. Pourquoi les nombres flottants surprennent

Les nombres binaires à virgule flottante ne représentent pas exactement toutes les fractions décimales. Pour une somme monétaire, une représentation décimale adaptée évite certaines erreurs d’arrondi.

## 17. La récursion a besoin d’une sortie

Une fonction récursive appelle une version plus petite du problème. Sans condition d’arrêt atteignable, les appels peuvent épuiser la pile.

## 18. Un index accélère certaines recherches

Un index évite souvent de parcourir toutes les lignes. Il occupe toutefois de l’espace et doit être entretenu lors des écritures.

## 19. Le tri stable conserve un ordre utile

Lorsque deux éléments ont la même clé, un tri stable conserve leur ordre relatif initial. Cela facilite certains tris successifs sur plusieurs critères.

## 20. Une file et une pile ne racontent pas la même histoire

Une file traite généralement le premier élément arrivé en premier. Une pile retire le dernier ajouté, comme une pile de livres.

## 21. Les graphes représentent aussi les relations sociales

Les sommets peuvent représenter des personnes et les arêtes leurs relations. Le graphe rend visibles des structures que des listes isolées masquent.

## 22. Le chemin le plus court dépend du coût choisi

Une route courte en kilomètres peut être longue en minutes. Un algorithme de chemin minimal optimise les poids qu’on lui fournit, pas tous les objectifs possibles.

## 23. Une recherche dichotomique exige un ordre

En éliminant la moitié de l’espace de recherche à chaque étape, elle gagne du temps. Mais cette élimination repose sur un ordre compatible avec la recherche.

## 24. La complexité décrit une croissance

Deux programmes peuvent avoir des performances proches sur dix éléments et diverger sur un million. La notation asymptotique décrit cette évolution plutôt qu’un chronomètre précis.

## 25. Une table de hachage peut rencontrer des collisions

Des clés différentes peuvent produire le même emplacement. Une table correcte dispose d’une stratégie pour gérer ces collisions.

## 26. Le parallélisme ne divise pas toujours le temps par deux

Une partie du travail peut rester séquentielle. La communication et la coordination entre tâches ajoutent aussi un coût.

## 27. Un ordinateur ne possède pas une mémoire uniforme

Les registres, caches, RAM et supports de stockage offrent différents compromis entre capacité et latence. Le placement des données influence les performances.

## 28. Les caractères et les octets sont différents

Un texte Unicode peut occuper plusieurs octets par caractère. Un symbole visible peut même réunir plusieurs points de code.

## 29. Une API est un contrat

Elle définit les opérations disponibles et la forme des échanges. Une documentation claire aide les programmes à communiquer sans connaître leurs détails internes.

## 30. Un code HTTP ne raconte pas toute l’erreur

Le statut indique une catégorie de résultat. Le corps de la réponse et le contexte permettent souvent de comprendre la cause précise.

## 31. Les transactions protègent les opérations liées

Une transaction permet de regrouper plusieurs changements dans une unité cohérente. Si une étape échoue, les changements peuvent être annulés ensemble.

## 32. Une contrainte vaut parfois mieux qu’une convention

Une règle d’unicité dans une base protège les données même lorsque plusieurs applications écrivent simultanément. Une simple convention dans le code ne garantit pas cela.

## 33. Les fuseaux horaires compliquent les calendriers

Un instant et une heure locale ne sont pas la même chose. Conserver le fuseau pertinent évite de déplacer involontairement un rendez-vous.

## 34. Le réseau n’est pas instantané

Les messages mettent du temps à circuler et peuvent être retardés. Les applications distribuées doivent considérer ces délais dans leur conception.

## 35. Une URL et un nom de domaine ne sont pas identiques

Le domaine identifie une partie de l’adresse. Une URL peut aussi préciser un protocole, un chemin et des paramètres.

## 36. Le navigateur est une plateforme de calcul

Il interprète du code, organise des documents et gère des interactions. Une page web moderne est souvent une application à part entière.

## 37. Le responsive design dépasse la largeur d’écran

La taille des textes, les modes d’entrée et les préférences d’accessibilité comptent également. Adapter une interface exige de considérer plusieurs usages.

## 38. Les couleurs ne suffisent pas à transmettre une information

Une erreur indiquée seulement en rouge peut être difficile à distinguer pour certains lecteurs. Un texte explicite et une icône apportent un autre repère.

## 39. Les images ont besoin d’alternatives

Un texte alternatif pertinent transmet l’information utile d’une image lorsque celle-ci ne peut être vue. Une image décorative n’exige pas la même description.

## 40. Le clavier reste un outil essentiel

Une interface qui fonctionne au clavier bénéficie aux utilisateurs de technologies d’assistance et à ceux qui préfèrent éviter la souris.

## 41. Une animation peut gêner la lecture

Le mouvement attire l’attention mais peut distraire. Respecter les préférences de mouvement réduit aide à rendre une interface plus confortable.

## 42. Le logiciel libre n’est pas dépourvu de règles

Une licence définit les droits et obligations associés au code. Un dépôt visible publiquement n’accorde pas automatiquement toutes les permissions de réutilisation.

## 43. Une dépendance ajoute aussi des responsabilités

Une bibliothèque évite de réinventer une solution. Ses mises à jour, sa compatibilité et sa maintenance deviennent néanmoins une partie du projet.

## 44. La documentation est une forme de conception

Expliquer les entrées, sorties et limites d’un module clarifie son rôle. Les ambiguïtés de conception apparaissent souvent pendant cette rédaction.

## 45. Un prototype ne valide pas la production

Une démonstration peut confirmer une idée sans couvrir les volumes réels, l’accessibilité ou les incidents. Les exigences de production nécessitent des vérifications supplémentaires.

## 46. Une erreur reproductible est une piste précieuse

Décrire les étapes, le résultat attendu et le résultat observé facilite le diagnostic. Une description vague oblige souvent à deviner.

## 47. Les journaux doivent respecter la vie privée

Un journal aide à comprendre une panne. Il ne devrait pas exposer inutilement les identifiants personnels ou les secrets des utilisateurs.

## 48. La sécurité commence avec les mises à jour

Une mise à jour peut corriger une faiblesse connue. Un système encore fonctionnel n’est pas nécessairement un système correctement entretenu.

## 49. Un mot de passe unique limite les conséquences

Réutiliser un même secret sur plusieurs sites expose plusieurs comptes si un service subit une fuite. Des secrets distincts réduisent cette dépendance.

## 50. L’authentification et l’autorisation sont distinctes

La première établit une identité. La seconde détermine quelles opérations cette identité peut effectuer.

## 51. Une notification inattendue mérite de la prudence

Un message urgent peut être trompeur. Vérifier une demande auprès du service par un canal habituel permet de réduire les risques.

## 52. Les permissions minimales réduisent les dommages

Un programme ne devrait recevoir que les accès dont il a besoin. Une permission inutile élargit les conséquences possibles d’une erreur.

## 53. La confidentialité ne se résume pas au chiffrement

Même lorsque le contenu est protégé, les métadonnées et les politiques de conservation peuvent révéler des informations. La protection doit couvrir l’ensemble du cycle des données.

## 54. Les données personnelles ne sont pas toutes nécessaires

Un formulaire peut souvent remplir sa fonction avec moins de champs. Réduire la collecte diminue les risques et simplifie la gestion.

## 55. Une signature numérique ne cache pas le message

Elle permet de vérifier certaines propriétés d’authenticité et d’intégrité. La confidentialité est un objectif distinct.

## 56. Le hasard informatique a plusieurs usages

Une simulation peut employer un générateur reproductible. Les applications de sécurité exigent des propriétés d’imprévisibilité différentes.

## 57. Une image numérique est une représentation

Les pixels échantillonnent une scène selon une résolution et des conventions de couleur. Une résolution supérieure ne garantit pas une meilleure information originale.

## 58. La fréquence d’échantillonnage compte

Un signal continu est représenté par des mesures discrètes. Un échantillonnage insuffisant peut créer des ambiguïtés sur le signal initial.

## 59. Le son compressé implique des choix

Certains formats éliminent des informations jugées moins perceptibles. D’autres conservent exactement les données initiales au prix d’une taille souvent différente.

## 60. Les données d’entraînement influencent les modèles

Un modèle apprend des régularités dans ses exemples. Des données peu représentatives peuvent limiter ses performances sur des situations nouvelles.

## 61. Une prédiction n’est pas une certitude

Un résultat probabiliste décrit une incertitude selon des hypothèses. Il ne garantit pas que l’événement annoncé se produira.

## 62. Le surapprentissage est une réussite trompeuse

Un modèle peut exceller sur ses données d’entraînement tout en échouant ailleurs. Des données de validation indépendantes aident à détecter cette situation.

## 63. Un jeu de test doit rester indépendant

Utiliser les résultats du test pour ajuster répétitivement un modèle peut biaiser l’évaluation. Une séparation rigoureuse préserve mieux sa valeur.

## 64. La corrélation ne suffit pas à expliquer une cause

Deux variables peuvent évoluer ensemble à cause d’un troisième facteur. Établir une causalité demande des hypothèses et une méthode appropriées.

## 65. Une mesure d’exactitude peut masquer des erreurs

Si une classe domine largement les données, une prédiction toujours identique peut obtenir une exactitude élevée. Examiner les erreurs par classe complète le diagnostic.

## 66. Un modèle peut changer de performance avec le temps

Les habitudes et les données évoluent. Un modèle évalué autrefois peut nécessiter une nouvelle validation lorsque son environnement change.

## 67. Un assistant IA ne remplace pas une expérience

Une explication générée peut fournir une hypothèse utile. Observer le phénomène ou exécuter le test apporte des preuves supplémentaires.

## 68. Un moteur de recherche et un modèle de langage diffèrent

Le premier retrouve des documents selon une requête. Le second génère une réponse à partir de régularités apprises et du contexte disponible.

## 69. La traduction automatique doit tenir compte du contexte

Un même mot peut avoir plusieurs sens. La phrase, le domaine et le public permettent de sélectionner une traduction plus pertinente.

## 70. Un prompt est une spécification partielle

Décrire le résultat attendu, les contraintes et les exemples aide à guider une génération. Il reste nécessaire de vérifier le résultat.

## 71. Une réponse longue peut manquer l’essentiel

La quantité de texte n’est pas une mesure fiable de qualité. Une réponse utile doit surtout être exacte, structurée et adaptée au problème.

## 72. Les unités changent le sens des nombres

Une valeur exprimée en millisecondes diffère de la même valeur en secondes. Associer systématiquement une unité réduit les erreurs d’interprétation.

## 73. Une médiane résiste à certaines valeurs extrêmes

La médiane dépend du rang des observations. Une valeur exceptionnellement grande peut modifier fortement la moyenne sans déplacer autant la médiane.

## 74. Une visualisation doit répondre à une question

Un histogramme montre une distribution, tandis qu’une courbe peut montrer une évolution temporelle. Le choix du graphique dépend de l’information recherchée.

## 75. Les données synthétiques ont des limites

Elles peuvent faciliter des expériences sans exposer des observations réelles. Leur utilité dépend de leur capacité à représenter les propriétés nécessaires.

## 76. Une simulation n’est pas le monde réel

Elle représente un système à travers des hypothèses. Comparer ses résultats aux observations permet d’identifier ce que le modèle ne capture pas.

## 77. La reproductibilité demande plus que le code

Les versions des dépendances, paramètres et données influencent les résultats. Les documenter aide une autre personne à refaire l’expérience.

## 78. Un format ouvert facilite les échanges

Une spécification accessible permet à différents logiciels de lire ou produire des fichiers compatibles. Cela réduit certaines dépendances à un outil unique.

## 79. La portabilité se vérifie

Un programme peut fonctionner sur une machine et échouer sur une autre en raison de différences d’environnement. Tester plusieurs configurations révèle ces écarts.

## 80. Un conteneur n’est pas une machine virtuelle complète

Les conteneurs isolent des processus en partageant généralement un noyau. Les machines virtuelles offrent un modèle d’isolation différent.

## 81. Le serveur et le client ont des responsabilités distinctes

Le client présente souvent l’interface et transmet des demandes. Le serveur applique les règles et gère les ressources partagées selon son architecture.

## 82. Le mode hors ligne doit prévoir les conflits

Deux appareils peuvent modifier la même information sans se consulter. Une stratégie de synchronisation doit définir comment réconcilier ces changements.

## 83. La redondance ne supprime pas toutes les pannes

Plusieurs copies peuvent tomber en panne pour une même cause si elles partagent une dépendance. La diversité des conditions compte également.

## 84. La dette technique n’est pas toujours un défaut immédiat

Un compromis peut accélérer un prototype. S’il reste sans suivi, il peut augmenter le coût des modifications futures.

## 85. Une revue de code est un échange

Elle aide à repérer des erreurs et à partager les connaissances. Les commentaires gagnent à expliquer les conséquences d’un choix plutôt qu’à juger la personne.

## 86. Les petits changements facilitent la compréhension

Un ensemble limité de modifications est généralement plus facile à examiner et à tester. Les dépendances entre changements doivent toutefois rester cohérentes.

## 87. Une architecture doit suivre les besoins

Découper un système en nombreux services n’améliore pas automatiquement son fonctionnement. La complexité supplémentaire doit répondre à des contraintes réelles.

## 88. Un bon exemple révèle une idée

Un exemple minimal peut montrer pourquoi une règle fonctionne. Un contre-exemple permet ensuite de préciser ses limites.

## 89. L’informatique est aussi une discipline humaine

Les logiciels sont conçus pour des usages et des personnes. Comprendre leurs besoins aide à choisir des solutions adaptées.

## 90. Apprendre à expliquer améliore la compréhension

Reformuler un concept avec ses propres mots révèle les étapes que l’on ne maîtrise pas encore. Une explication claire peut servir de test personnel.
