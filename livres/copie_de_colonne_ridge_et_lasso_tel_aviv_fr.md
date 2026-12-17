# Que change une colonne copiée ?

La même mesure apparaît deux fois dans un tableau. La seconde colonne n’apporte aucune information. Pourtant, la prévision d’une régression peut changer. Comment est-ce possible ?

## 1   Un capteur et un budget

Le capteur indique 1 et la cible vaut 3. Sans constante, la prévision est le coefficient b. Minimisez le carré de l’écart à 3 en imposant que le carré de b ne dépasse pas 1. Recommencez en imposant que la valeur absolue de b ne dépasse pas 1.

## 2   Une copie du même capteur

Les deux colonnes valent maintenant 1. Seule la somme des deux coefficients détermine la prévision. Gardons le même budget dans chacun des deux modèles. Voici les régions permises pour les coefficients.

![À gauche, le disque de rayon 1 pour ridge. À droite, le losange dont les quatre sommets sont sur les axes pour le lasso.](ridge_et_lasso_sur_deux_colonnes_identiques_fr.svg)

$$\mathrm{Ridge}\quad b_1^2+b_2^2\leq 1\qquad \mathrm{Lasso}\quad |b_1|+|b_2|\leq 1$$

Tracez dans chaque figure la droite sur laquelle la somme vaut 1. Déplacez-la parallèlement pour augmenter la somme. Où se trouve le dernier contact avec la région autorisée ? Ce contact est-il un point ou un segment ?

> Si un algorithme donne un coefficient nul à la seconde colonne, peut-on conclure que le premier capteur est plus utile ?

Dans le sujet de Tel-Aviv, la contrainte porte sur les coefficients. La page 198 ajoute une pénalité à la perte. Essayez de distinguer ces deux formulations.

Adapté de l’examen blanc 1 de Statistical Learning de Saharon Rosset, université de Tel-Aviv, 2024-2025, question 1.

# Une prévision unique, plusieurs explications

## Avant la copie

Dans les deux cas, le coefficient doit rester entre -1 et 1. Tant que la prévision est inférieure à 3, l’augmenter réduit la perte. Le meilleur choix est donc 1. L’erreur au carré vaut 4.

## Ridge · Un point de contact

Sur le disque, la plus grande somme est obtenue lorsque les deux coefficients sont égaux. Une identité suffit pour le prouver.

$$(b_1+b_2)^2=2(b_1^2+b_2^2)-(b_1-b_2)^2\leq 2$$

Pour atteindre la borne avec une somme positive, il faut épuiser le budget et annuler la différence. Les deux coefficients valent donc chacun un sur racine de deux. La prévision passe de 1 à environ 1,414. Cette hausse provient uniquement du changement de représentation.

## Lasso · Tout un segment

La somme des coefficients ne peut dépasser celle de leurs valeurs absolues. Elle reste donc au plus égale à 1. Tout couple de la forme suivante atteint cette limite.

$$(b_1,b_2)=(u,1-u)\qquad 0\leq u\leq1$$

Les couples (1, 0), (1/2, 1/2) et (0, 1) donnent la même prévision. Le modèle peut attribuer tout le poids à l’une ou l’autre copie. Comme il s’agit de la même mesure, aucune de ces répartitions ne prouve une différence d’utilité.

## Retour à la pénalité de la page 198

À somme b fixée, la plus petite somme de carrés s’obtient en partageant le poids également. Le coût de la pénalité ridge sur cette variable est alors divisé par deux.

$$b_1^2+b_2^2=\frac{b^2}{2}+\frac{(b_1-b_2)^2}{2}$$

Pour une pénalité de facteur 1, le critère initial est le carré de l’écart entre 3 et b, auquel on ajoute le carré de b. Après copie, le second terme est réduit de moitié. En dérivant, on trouve des prévisions de 1,5 puis 2.

> Avant d’interpréter un coefficient, vérifiez l’origine des colonnes. Une même mesure peut arriver sous deux noms ou dans deux unités différentes.
