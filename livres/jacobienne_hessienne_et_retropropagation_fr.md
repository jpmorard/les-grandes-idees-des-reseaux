# Deux entrées, deux sorties, quatre pentes

Deux réglages u et v alimentent un calcul. La première sortie additionne u et le double de v. La seconde multiplie u par v. Avant de toucher aux réglages, on voudrait prévoir quelle sortie réagira le plus.

$$F(u,v)=(u+2v,\ uv),\qquad F(1,2)=(5,2)$$

![Le calcul et ses quatre dérivées partielles au point (1, 2). Chaque ligne correspond à une sortie et chaque colonne à une entrée.](jacobienne_deux_sorties_fr.svg)

## Lire la jacobienne

La matrice des dérivées premières s’appelle la jacobienne J. Sa ligne i donne les sensibilités de la sortie i. Sa colonne j décrit l’effet d’une variation de l’entrée j. Avec m sorties et n entrées, elle a m lignes et n colonnes.

À v fixé, les deux pentes par rapport à u valent 1 et v. À u fixé, celles par rapport à v valent 2 et u. Au point (1, 2), retrouvez les quatre cases du dessin.

## Prédire avant de calculer

Augmentons u de 0,1 et diminuons v de 0,1. Le produit de J par ce déplacement prédit la variation des deux sorties. Pouvez-vous retrouver le terme oublié ?

**Corrigé.** La première variation vaut 0,1 - 0,2 = -0,1. La seconde est estimée à 0,2 - 0,1 = 0,1. Or 1,1 × 1,9 vaut 2,09. Le produit des deux déplacements vaut -0,01 et explique exactement la différence. Diviser les déplacements par dix divise ce reste par cent.

# Pourquoi la rétropropagation transpose J

Les sorties visées sont 4 et 0. Au point (1, 2), l’erreur e, définie cette fois comme prévision moins cible, vaut (1, 2). Nous choisissons pour perte la moitié du carré de sa norme. Le facteur un demi simplifie le calcul des dérivées.

$$L=\frac{1}{2}\sum_i e_i^2,\qquad e_i=F_i-y_i$$

## Suivre un réglage jusqu’à la perte

Une entrée peut contribuer à plusieurs sorties. Pour la dérivée par rapport à l’entrée j, la règle de composition impose de suivre tous les chemins, puis de sommer leurs contributions.

$$\frac{\partial L}{\partial x_j}=\sum_i e_i\frac{\partial F_i}{\partial x_j}=\sum_i J_{ij}e_i,\qquad \nabla L=J^\top e$$

Pour obtenir la composante j, il faut la colonne j de J. La transposée met cette colonne en ligne. On remonte ainsi d’une erreur à m composantes vers n dérivées.

## Un test qui détecte un mauvais sens

Au point (1, 2), le gradient vaut (1 × 1 + 2 × 2, 2 × 1 + 1 × 2) = (5, 4). Pourtant oublier la transposée donnerait la même réponse. Pourquoi ?

**Corrigé.** Ici J est symétrique. Essayez (2, 3). Les sorties valent (8, 6), donc e = (4, 6). Les lignes de J valent (1, 2) et (3, 2). La bonne réponse est (22, 20). Le produit Je donne (16, 24). Un seul exemple trop régulier aurait caché la faute.

## Généraliser à une couche

Pour une couche linéaire de sortie Wx et un gradient g reçu de la couche suivante, chaque poids de la ligne i agit uniquement sur la sortie i. La dérivée par rapport au poids de colonne j vaut donc le produit de deux composantes.

$$\frac{\partial L}{\partial W_{ij}}=g_i x_j,\qquad \nabla_W L=gx^\top$$

# La pente ne dit pas tout

Sur une coupe du relief, le gradient indique la pente. La hessienne H rassemble les dérivées secondes d’une fonction scalaire. Quand celles-ci sont continues, les deux ordres de dérivation donnent le même résultat. H est alors symétrique.

## Du gradient à la courbure

Reprenons la perte précédente. En dérivant le produit de chaque erreur par sa pente, on obtient deux contributions. La première contient les dérivées de l’erreur. La seconde fait intervenir la courbure de la sortie.

$$H_{jk}=\sum_i J_{ij}J_{ik}+\sum_i e_i\,\frac{\partial^2F_i}{\partial x_j\partial x_k}$$

Au point (1, 2), les deux diagonales de J transposée fois J valent 5 et les termes croisés valent 4. La première sortie est affine. La dérivée mixte de uv vaut 1. La seconde erreur vaut 2. Les termes croisés de H deviennent donc 4 + 2 = 6.

## Éprouver deux directions

Pour un déplacement t fois une direction d, la dérivée seconde le long de la droite vaut d transposée fois H fois d. Écrivons d = (a, b).

$$d^\top H d=5a^2+12ab+5b^2$$

> Que donnent les directions (1, 1) et (1, -1) ?

**Corrigé.** Elles donnent 22 et -2. Selon la direction, la pente augmente ou diminue. La perte ne peut donc pas être convexe dans tout un voisinage. Ici le gradient est non nul. Il serait faux de conclure à un point stationnaire.

## Si le gradient s’annule

Une hessienne strictement positive dans chaque direction non nulle garantit alors un minimum local strict pour une fonction de classe C². Si elle est nulle, comparez t à la puissance quatre et son opposé en zéro. Même pente, même dérivée seconde, conclusions opposées.

# Choisir un pas qui ne fait pas diverger

Deux coordonnées se corrigent à des vitesses différentes. Considérons une perte dont les courbes de niveau sont des ellipses, de minimum zéro à l’origine. Sa hessienne a pour diagonale 1 et 4, et ses deux termes croisés sont nuls.

$$L(u,v)=\frac{1}{2}(u^2+4v^2),\qquad \nabla L=(u,4v)$$

## La preuve tient dans deux suites

À chaque étape, retranchons au point courant le gradient multiplié par un pas constant positif h. Les coordonnées suivent deux suites géométriques indépendantes.

$$u_{k+1}=(1-h)u_k,\qquad v_{k+1}=(1-4h)v_k$$

Une suite géométrique converge vers zéro pour toute valeur initiale si et seulement si la valeur absolue de sa raison est strictement inférieure à 1. La première condition impose un pas entre 0 et 2, la seconde entre 0 et 0,5. Il faut satisfaire les deux.

$$|1-h|<1\quad\mathrm{et}\quad|1-4h|<1\quad\Longleftrightarrow\quad 0<h<\frac{1}{2}$$

## Le piège de l’essai sur un axe

Essayez h = 0,6 en partant de (1, 0), puis de (1, 0,01). Le premier essai permet-il d’approuver ce réglage ?

**Corrigé.** Sur l’axe, v reste nul et u est multiplié par 0,4. Dans le second essai, v change de signe et sa taille est multipliée par 1,4. Après vingt pas, sa valeur absolue dépasse 8. La convergence observée sur l’axe était trompeuse.

Pour une forme quadratique strictement convexe, le même raisonnement dans une base orthonormale de vecteurs propres donne la borne 2 divisée par la plus grande valeur propre de H. Un modèle non linéaire peut changer de courbure au fil des pas.
