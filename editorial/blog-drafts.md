# Carnet éditorial informatique — brouillons pour blog

Ces 15 textes courts sont des brouillons originaux à relire avant publication. Aucun calendrier de diffusion externe, aucune intégration financière.

## 1. Un ordinateur rapide peut produire une mauvaise réponse

La vitesse mesure le temps de calcul, pas la validité du résultat. Un programme qui trie mal un tableau reste incorrect même s’il termine en une milliseconde.

**Question :** Comment distinguez-vous rapidité et qualité ?

## 2. Le code le plus court n’est pas toujours le meilleur

Une expression compacte peut cacher plusieurs opérations et rendre les erreurs difficiles à isoler. La lisibilité aide les personnes qui devront modifier le programme.

**Question :** Quand privilégiez-vous la concision ?

## 3. Une sauvegarde n’est utile que si elle est restaurable

Copier des fichiers ne suffit pas : une restauration d’essai permet de vérifier que les données sont complètes et utilisables.

**Question :** Avez-vous déjà testé la restauration de vos fichiers ?

## 4. Pourquoi les tests ne prouvent pas tout

Un test vérifie un comportement pour certaines entrées. Des cas limites oubliés peuvent encore révéler une erreur malgré une suite entièrement verte.

**Question :** Quel cas limite testeriez-vous pour une calculatrice ?

## 5. Une IA peut inventer une référence

Un modèle de langage produit des réponses plausibles sans garantir leur exactitude. Une référence doit être contrôlée à partir du document original.

**Question :** Comment vérifiez-vous une citation ?

## 6. Un graphique peut être exact et trompeur

Une échelle verticale tronquée peut amplifier visuellement une petite différence. Les unités et les axes font partie de l’information.

**Question :** Que regardez-vous en premier sur un graphique ?

## 7. Pourquoi zéro n’est pas une donnée manquante

Zéro est une valeur numérique. Une observation absente signifie que la valeur est inconnue ; la remplacer arbitrairement peut modifier une moyenne.

**Question :** Comment représenter une absence dans un tableau ?

## 8. Une moyenne peut cacher deux populations

Deux groupes très différents peuvent avoir une moyenne globale identique à celle d’un groupe homogène. La dispersion donne un contexte indispensable.

**Question :** Quelle autre statistique ajouteriez-vous ?

## 9. Le cache échange de la fraîcheur contre de la vitesse

Conserver un résultat évite de répéter un calcul ou un téléchargement. Mais une copie ancienne peut ne plus correspondre à la source.

**Question :** Dans quel cas faut-il privilégier une donnée fraîche ?

## 10. Pourquoi Git ne remplace pas une sauvegarde complète

Git conserve les versions des fichiers suivis. Les fichiers ignorés, données externes et modifications non enregistrées peuvent rester hors de son historique.

**Question :** Quels fichiers de projet sauvegardez-vous séparément ?

## 11. Une base de données n’est pas un simple tableau

Elle impose des contraintes, gère des relations et permet des opérations concurrentes. Ces propriétés évitent certaines incohérences impossibles à contrôler avec un tableau isolé.

**Question :** Quelle contrainte vous semble essentielle ?

## 12. La compression a des limites

Une compression sans perte permet de reconstruire exactement les données initiales. Toutes les entrées ne peuvent pas être raccourcies par le même algorithme.

**Question :** Pourquoi une archive déjà compressée rétrécit-elle peu ?

## 13. Le chiffrement et le hachage ne sont pas synonymes

Le chiffrement permet une récupération avec la clé appropriée. Une fonction de hachage produit une empreinte conçue pour ne pas permettre cette récupération directement.

**Question :** Dans quel cas une empreinte est-elle utile ?

## 14. La synchronisation n’est pas une sauvegarde

Synchroniser reproduit les changements, parfois aussi les suppressions. Une sauvegarde versionnée peut conserver un état antérieur.

**Question :** Comment protégeriez-vous un document important ?

## 15. Une interface simple peut cacher un système complexe

Un bouton peut déclencher une validation, une transaction et plusieurs vérifications. La simplicité visuelle n’implique pas une architecture triviale.

**Question :** Quelle interface vous paraît particulièrement réussie ?
