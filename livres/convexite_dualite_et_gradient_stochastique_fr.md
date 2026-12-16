# Deux sondes, un minimum

Deux sondes indépendantes mesurent la même grandeur sans biais. En unités choisies, leurs erreurs ont pour variances 1 et 2. Donnons-leur des poids x et y de somme 1. Pour alléger la dérivée, minimisons la moitié de la variance de la mesure combinée.

$$f(x,y)=\frac{x^2+2y^2}{2},\qquad x+y=1$$

![Le coût sur la droite des poids admissibles atteint un tiers quand le poids de la première sonde vaut deux tiers.](minimum_et_borne_duale_fr.svg)

## Quand une corde reste au-dessus de la courbe

Une fonction sur un domaine convexe est convexe si sa valeur entre deux points A et B ne dépasse jamais la moyenne pondérée des deux valeurs. Pour tout t entre 0 et 1, on exige

$$f((1-t)A+tB)\leq (1-t)f(A)+t f(B).$$

En développant, la différence entre le membre de droite et celui de gauche vaut ici t(1 - t) fois f(A - B). Elle est positive pour deux points distincts et t strictement intérieur. Deux points différents ne peuvent donc pas tous deux minimiser le coût sur la droite. Leur milieu ferait mieux.

> Remplacez y par 1 - x. Quelle part revient à la sonde la plus précise ?

**Corrigé.** Le coût s’écrit 1/3 + 3(x - 2/3)² / 2. Le minimum vaut 1/3 pour x = 2/3 et y = 1/3. La variance correspondante est le double du coût, soit 2/3.

# Une preuve du minimum par en dessous

Comment certifier le résultat sans éliminer une variable ? Ajoutons au coût un multiple de l’écart à la contrainte. Le multiplicateur de Lagrange, noté lambda, peut être tout réel puisque la contrainte est une égalité.

$$L(x,y,\lambda)=f(x,y)+\lambda(1-x-y)$$

## Pourquoi une borne inférieure ?

Fixons lambda. Pour tout couple admissible, le terme ajouté est nul. Si l’on minimise L sur le plan entier, on peut seulement descendre plus bas ou rester au même niveau. Ce minimum, appelé valeur de la fonction duale g, est donc inférieur ou égal au coût de chaque solution admissible. C’est la dualité faible.

$$L=\frac{(x-\lambda)^2}{2}+(y-\lambda/2)^2+\lambda-\frac{3\lambda^2}{4}$$

Les deux carrés s’annulent ensemble pour x égal à lambda et y égal à sa moitié. Il reste à chercher la plus haute des bornes ainsi obtenues.

$$g(\lambda)=\lambda-\frac{3}{4}\lambda^2=\frac{1}{3}-\frac{3}{4}(\lambda-2/3)^2$$

## Faire coïncider les deux valeurs

Avec lambda égal à 2/3, le meilleur couple du plan vérifie justement la contrainte. Nous avons à la fois un coût réalisable de 1/3 et une preuve qu’aucun coût inférieur ne convient. L’écart de dualité est nul dans ce problème. Ce résultat demande une justification pour chaque nouvelle famille de problèmes.

> Le choix lambda égal à 1 donne-t-il une autre preuve du même minimum ?

**Corrigé.** Il donne 1/4 comme borne. Le couple qui annule alors les carrés a pour somme 1,5. Cette borne laisse un écart de 1/12 avec le meilleur coût connu.

# Retrouver la marge du SVM par le calcul

La page 176 montre que les centres des anneaux suffisent à borner la marge. Travaillons sur leur seule hauteur z. Le niveau faible est à 1, le fort à 9. On veut un score wz + b au plus égal à -1 en bas et au moins égal à 1 en haut.

$$w+b\leq -1,\qquad 9w+b\geq 1,\qquad \min_{w,b}\ \frac{w^2}{2}$$

Entre les niveaux de score -1 et 1, la largeur vaut 2 divisée par la valeur absolue de w. Minimiser le carré de w maximise cette largeur. En soustrayant les contraintes, on obtient 8w au moins égal à 2. Le meilleur w vaut 1/4 et impose b = -5/4. Le score s’annule à la hauteur 5.

## Où apparaissent les vecteurs de support ?

Récrivons les deux contraintes avec des membres de gauche négatifs ou nuls. Leurs multiplicateurs a et c sont positifs ou nuls pour que l’ajout ne puisse jamais augmenter le coût d’un point admissible.

$$L=\frac{w^2}{2}+a(1+w+b)+c(1-9w-b)$$

Si a et c diffèrent, b peut envoyer L vers moins l’infini. Prenons donc a = c. Le minimum en w est atteint pour w = 8a. Quelle valeur de a donne la meilleure borne ?

$$g(a)=2a-32a^2=\frac{1}{32}-32(a-1/32)^2$$

**Corrigé.** Les deux multiplicateurs valent 1/32. Le coût primal vaut aussi 1/32. Les deux hauteurs sont sur les bords de la marge. Une contrainte stricte avec un multiplicateur positif aurait créé un écart.

Pour des vecteurs, la dérivée en w exprime ce dernier comme une somme des entrées transformées, pondérées par leurs signes et leurs multiplicateurs. Le score d’une autre entrée utilise alors des produits scalaires. Voilà le lien avec le noyau de la page 178.

# Quand une seule observation donne la direction

Une sonde a livré deux valeurs, 1 et 3. On cherche la meilleure prévision constante w. Pour chaque valeur y, la perte vaut la moitié du carré de l’erreur. Le gradient de la moyenne des deux pertes s’annule en 2.

$$F(w)=\frac{(w-1)^2+(w-3)^2}{4},\qquad F'(w)=w-2$$

## Faire moins de calculs à chaque pas

Sur une grande base, on peut tirer une observation Y au hasard, avec remise, indépendamment des tirages passés. La descente de gradient stochastique, souvent abrégée SGD en anglais, remplace le gradient complet par celui de l’observation tirée.

$$G=w-Y,\qquad w_{\mathrm{suivant}}=w-hG$$

Si les deux lignes sont équiprobables, à w fixé, la moyenne de G vaut w - 2. L’estimation est sans biais. Pourtant, même en 2, le gradient tiré vaut 1 ou -1. Un pas constant positif fait quitter le minimum.

## Une règle d’échantillonnage qui change la cible

La file d’attente livre la première ligne trois fois sur quatre. Quelle prévision annule désormais le gradient moyen ? Comment garder le critère de départ si les probabilités de tirage sont connues ?

**Corrigé.** La moyenne tirée vaut 0,75 × 1 + 0,25 × 3 = 1,5. Multiplions chaque gradient par le rapport entre sa probabilité visée et sa probabilité réelle, soit 2/3 pour la première ligne et 2 pour la seconde.

$$\frac{3}{4}\,\frac{2}{3}(w-1)+\frac{1}{4}\,2(w-3)=w-2$$

Ces poids ne peuvent restaurer une ligne jamais tirée. De très grands poids amplifient aussi les fluctuations. Avant de modifier le pas, vérifiez qui entre réellement dans chaque lot.
