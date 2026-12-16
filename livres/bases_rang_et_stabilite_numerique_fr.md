# Deux coordonnées pour un seul point

Deux sondes relèvent des écarts de délai de 3 et 1 ms. L’une des équipes voit le couple (3, 1). L’autre souhaite séparer le décalage commun et l’écart entre les deux sondes. Combien d’informations conserve-t-elle ?

![Le même point a pour coordonnées 3 et 1 sur les axes usuels, ou 2 et 1 sur les axes de somme et de différence.](deux_bases_un_vecteur_fr.svg)

## Construire une base

Appelons u le vecteur (1, 1) et v le vecteur (1, -1). Ajouter u augmente les deux mesures ensemble. Ajouter v augmente la première et diminue la seconde. Pour écrire (x, y) sous la forme au + bv, résolvons les deux équations.

$$x=a+b,\quad y=a-b\qquad\Longrightarrow\qquad a=\frac{x+y}{2},\quad b=\frac{x-y}{2}$$

On peut représenter tout couple et la représentation est unique. C’est la définition d’une base. Pour (3, 1), les nouvelles coordonnées sont (2, 1). La matrice de passage a pour colonnes u et v. Multipliée par la colonne (2, 1), elle redonne (3, 1).

## La longueur a-t-elle changé ?

**Corrigé.** Dans les axes usuels, le carré de la longueur vaut 10. Les nouveaux axes sont perpendiculaires mais chaque vecteur de base a une norme égale à la racine de 2. Il faut donc calculer 2 × 2² + 2 × 1² = 10. La somme naïve des carrés donnerait 5.

# Deux colonnes et un seul renseignement

Un modèle reçoit la charge x d’un lien et son double. La matrice X a pour première colonne les valeurs 1, 2 et 3, pour seconde les valeurs 2, 4 et 6. Avec deux colonnes, peut-on retrouver deux effets distincts ?

## Chercher le mouvement invisible

Pour des poids a et b, la prévision est la même que celle obtenue avec la seule colonne x et un poids a + 2b.

$$Xw=ax+2bx=(a+2b)x,\qquad X\binom{-2}{1}=0$$

Le noyau d’une matrice est l’ensemble des vecteurs qu’elle envoie sur zéro. Ici, tout déplacement des poids dans la direction (-2, 1) laisse les prévisions inchangées.

> Que se passe-t-il si on remplace les poids (3, 0) par (1, 1) ?

**Corrigé.** Les deux couples prédisent (3, 6, 9). Les colonnes de X n’engendrent qu’une droite. La dimension de cet espace, appelée rang, vaut 1. Le noyau a lui aussi une dimension. Leur somme redonne le nombre de colonnes.

## Quand les équations normales ont-elles une solution unique ?

Pour tout vecteur h de la bonne taille, on peut regrouper les facteurs.

$$h^\top X^\top Xh=(Xh)^\top(Xh)=\|Xh\|^2$$

Si Xh est nul, alors X transposée fois Xh est nul. Dans l’autre sens, la formule impose une norme au carré nulle, donc Xh nul. Les deux matrices X et X transposée fois X ont le même noyau. La matrice carrée des équations normales est inversible exactement quand les colonnes de X sont indépendantes.

Un nouvel échantillon de la même forme ne séparera jamais les deux poids. Il faut une autre mesure ou une contrainte justifiée.

# Une petite erreur, un grand déplacement

Une expérience donne deux lectures. Le premier canal transmet la première composante telle quelle. Le second atténue la seconde composante d’un facteur cent. Les grandeurs sont ici sans unité.

$$A(u,v)=(u,\ 0{,}01v),\qquad A^{-1}(s,t)=(s,\ 100t)$$

## Comparer les erreurs relatives

La lecture (1, 0) donne la solution (1, 0). Le second canal enregistre soudain 0,01 au lieu de zéro. Mesurez la taille du changement avec la norme euclidienne de la page 10, puis divisez par la taille de la valeur initiale.

**Corrigé.** La lecture change de 0,01, soit 1 %. La solution devient (1, 1). Elle s’est déplacée de 1, soit 100 %. L’équation conserve une solution unique. Sa sensibilité à une perturbation est le problème.

## Justifier la borne

Pour une matrice carrée inversible A, notons b le vecteur lu et x la solution non nulle. La norme d’une matrice est ici le plus grand facteur d’amplification des longueurs. Une perturbation de b produit le déplacement suivant.

$$\|\Delta x\|\leq\|A^{-1}\|\,\|\Delta b\|,\qquad \|b\|\leq\|A\|\,\|x\|$$

En multipliant ces deux inégalités et en divisant par les normes non nulles, on obtient une borne pour l’erreur relative.

$$\frac{\|\Delta x\|}{\|x\|}\leq\kappa(A)\frac{\|\Delta b\|}{\|b\|},\qquad \kappa(A)=\|A\|\,\|A^{-1}\|$$

Ce nombre de conditionnement est le rapport des valeurs singulières extrêmes de la page 39. Ici il vaut 100. Une perturbation du seul premier canal n’atteindrait pas ce facteur. Distinguez la sensibilité du problème des erreurs de l’algorithme choisi.

# Pourquoi pénaliser une grande solution ?

Reprenons le canal faible. Son gain s vaut 0,01. La lecture t vaut 0,01. La division directe donne une composante v égale à 1. Quand le bruit de mesure est comparable à t, comment limiter son amplification ?

## Dériver le réglage régularisé

Ajoutons au carré du résidu un coût proportionnel au carré de la solution. Le coefficient de pénalisation est positif. C’est le principe de la régression ridge, ici sur un seul axe.

$$J(v)=(sv-t)^2+\lambda v^2,\qquad J'(v)=2(s^2+\lambda)v-2st$$

La dérivée s’annule en un seul point et sa pente est positive. On obtient donc le minimum global.

$$\widehat v=\frac{s}{s^2+\lambda}\,t$$

Lorsque s est fixé, le facteur appliqué à t diminue avec la pénalité. Avec une pénalité nulle et s non nul, on retrouve la division par s.

> Essayez une pénalité de 0,0001. Quelle erreur faites-vous si la vraie valeur est 1 ?

**Corrigé.** Le numérateur st vaut 0,0001 et le dénominateur 0,0002. La solution vaut 0,5. Si la vraie valeur était 1 et la lecture exacte, on a introduit une erreur de 0,5. Si la vraie valeur était zéro, on a divisé par deux l’erreur due à cette lecture.

## Passer du canal au modèle

Une décomposition en valeurs singulières exprime le problème dans des directions orthogonales. Avec une pénalité sur la norme au carré, chaque direction suit le calcul précédent. Changer les unités d’une colonne change le sens de cette pénalité.

Dans le notebook, décidez du réglage sur une série de validation. Expliquez pourquoi choisir la pénalité après avoir regardé la réponse du test rendrait l’évaluation optimiste.
