# Quelle question poser ensuite ?

Un camarade détient la règle secrète de la page 231. Vous pouvez lui demander la classe de deux mots de trois bits, puis vous devez classer les huit mots. Chaque demande coûte un jeton. Comment dépenser les deux jetons ?

## 1   Quatre règles encore possibles

La règle donne 0 pour 000 et 1 pour 001. Chaque mot et son complément ont des classes opposées. Ainsi, 111 vaut 1 et 110 vaut 0. Il reste deux paires libres. Dans le tableau, une ligne représente une règle possible.

![Les colonnes 010 et 101 sont opposées dans chaque ligne. Les colonnes 010 et 011 donnent les quatre couples possibles.](apprentissage_actif_quatre_regles_deux_questions_fr.svg)

Cachez trois colonnes. Si la réponse pour 010 est 1, quelles lignes restent possibles ? Que dira votre camarade pour 101 ? Faut-il lui poser la question ?

## 2   Deux stratégies à comparer

Alice demande 010 puis 101. Bilal demande 010 puis 011. Pour chaque règle secrète, écrivez les deux réponses entendues par Alice, puis celles entendues par Bilal. Qui peut retrouver la règle à coup sûr ?

Imaginez maintenant que vous puissiez adapter chaque question aux réponses précédentes. Un seul jeton permet-il de gagner à tous les coups ? Expliquez pourquoi.

## 3   Et avec quatre bits ?

À la page 232, il restait 64 règles. Les classes de 0000 et 0001 sont données et la contrainte sur les compléments reste en vigueur. Combien de jetons faut-il prévoir dans le pire cas ? Proposez une liste de questions.

> Avant de demander une étiquette, imaginez les deux réponses. Dans chaque cas, quelles règles disparaîtraient ?

# Comment économiser une étiquette ?

## Une deuxième question qui ne dit rien de neuf

Si 010 vaut 1, les lignes C et D restent en lice. Elles donnent toutes deux 0 pour 101. Si 010 vaut 0, les lignes A et B restent en lice et toutes deux donnent 1 pour 101. Quel que soit le premier résultat, Alice connaît le second avant de dépenser son dernier jeton.

Bilal distingue A, B, C et D grâce aux couples 00, 01, 10 et 11. Les deux valeurs apprises imposent aussi les classes de 101 et de 100. Avec les deux paires déjà connues, tous les mots sont classés.

## Peut-on faire mieux ?

Une réponse binaire a deux issues. Avec une seule question, on ne peut donc pas distinguer quatre règles. Même si la question suivante dépend des réponses précédentes, chaque étape multiplie au plus par deux le nombre de feuilles de l’arbre de décision.

$$2^q\geq N\qquad q\geq\lceil\log_2 N\rceil$$

Ici N désigne le nombre de règles à départager et q le nombre maximal de questions. Pour quatre bits, cinq questions donnent au plus 32 feuilles pour 64 règles. Six suffisent en demandant 0010, 0011, 0100, 0101, 0110 et 0111. On prend un mot de chacune des six paires libres. La borne est atteinte dans cet exemple.

## L’apprentissage actif

Quand les étiquettes coûtent cher, le modèle peut choisir les exemples à faire annoter. Ici, une bonne question sépare les règles restantes en deux groupes de même taille. Pour d’autres familles, une telle question peut manquer.

Ce raisonnement suppose une règle fixe parmi les candidates et des réponses exactes. Si la personne se trompe, éliminer une ligne au premier désaccord peut écarter la bonne règle. Si vous voulez mesurer le taux d’erreur sur le terrain, gardez aussi un test représentatif indépendant des choix de questions.

> Savoir quelle règle convient parmi quatre candidates et mesurer sa qualité sur une population sont deux tâches distinctes.
