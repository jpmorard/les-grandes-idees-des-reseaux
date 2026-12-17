# Trente essais et aucune fausse alerte

Page 268, une suite de douze lancers indépendants d’une pièce équilibrée est signalée si elle change de chiffre au moins dix fois. La règle signale 24 des 4 096 suites possibles. Trente élèves tirent chacun une suite, indépendamment les uns des autres. Aucune ne déclenche le signal.

## Collège   Est-ce étonnant ?

Coloriez 24 cases dans une grille de 4 096 cases. À quel résultat vous attendez-vous le plus souvent sur un tirage ? Combien de cases sur 4 096 correspondent à une absence de signal ? Sur une classe, risque-t-on de ne voir que des cases non coloriées ?

![La hauteur des barres indique la probabilité de ne voir aucune fausse alerte. Elle baisse avec le nombre de suites indépendantes.](risque_d_une_classe_sans_fausse_alerte_fr.svg)

## Lycée   Donnez un nombre

Calculez la probabilité de ne rien signaler sur deux suites, puis sur trente. Pourquoi faut-il multiplier les probabilités ? Le calcul resterait-il valable si toute la classe recopiait le même tirage ?

## Prépa   Combien de suites prévoir ?

Cherchez le plus petit nombre entier de suites indépendantes qui donne au moins 95 % de chances de voir une fausse alerte ou davantage. Vérifiez le résultat avec l’entier précédent. Le logarithme d’un nombre compris entre zéro et un est négatif. Que devient le sens de l’inégalité ?

## Master   Inversez la question

On reçoit maintenant un autre détecteur. Son taux de fausses alertes est inconnu. On ne voit aucun signal sur trente essais indépendants de même probabilité. Pour quel taux la probabilité de ce résultat serait-elle exactement de 5 % ?

> Choisissez votre niveau de départ. Après le calcul, expliquez le résultat à une personne qui ne connaît pas les logarithmes.

# Zéro observation, risque non nul

## Collège   Comparer des parts

Il reste 4 072 cases sans signal. Il suffit que chacun tombe dans cette grande zone pour que la classe entière ne voie rien. Cela peut arriver même si les 24 cases coloriées existent.

## Lycée   Calculer le complément

Notons p la probabilité de signaler une suite issue de la pièce. L’absence de signal sur toutes les suites est une intersection. L’indépendance permet de multiplier les probabilités.

$$p=\frac{24}{4096}\qquad P(0\ \mathrm{signal})=(1-p)^{30}\simeq 0{,}8384$$

On ne voit donc rien dans environ 84 classes sur 100 en moyenne. Si les trente élèves recopient une seule suite, la probabilité de ne rien voir vaut 1 - p, soit environ 99,41 %. Le nombre de feuilles a changé, le nombre de tirages reste un.

## Prépa   Fixer la taille de l’expérience

Avoir au moins un signal avec probabilité au moins 0,95 revient à faire descendre la probabilité de zéro signal à 0,05 ou moins.

$$(1-p)^n\leq 0{,}05\quad\Longleftrightarrow\quad n\geq\frac{\ln(0{,}05)}{\ln(1-p)}$$

La division par un nombre négatif renverse le sens. Avec 509 suites, la probabilité de ne rien voir vaut environ 5,023 %. Avec 510, elle tombe à 4,993 %. Il faut donc 510 suites.

## Master   Borner un taux inconnu

Pour le second détecteur, résolvons la même égalité en prenant le taux u comme inconnue. On fixe les trente essais à l’avance.

$$(1-u)^{30}=0{,}05\qquad u=1-0{,}05^{1/30}\simeq 0{,}0950$$

C’est la borne supérieure de confiance binomiale exacte à 95 %, unilatérale, pour zéro signal observé. Au-dessus de 9,50 % environ, la probabilité d’observer zéro signal serait inférieure à 5 %. Cette probabilité concerne les observations pour un taux fixé.

> Une expérience peut manquer une erreur réelle. Annoncez le nombre d’essais indépendants avec le nombre d’erreurs.
