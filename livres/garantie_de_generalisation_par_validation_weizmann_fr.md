# Une petite erreur en moyenne suffit-elle ?

À la page 213, on évalue vingt règles déjà fixées. Cette fois, la règle dépend des données qui ont servi à l’apprendre. On aimerait savoir à quelle fréquence un nouvel entraînement donnera une bonne règle.

## 1   Une promesse à examiner

La perte par exemple est comprise entre 0 et 1. Le risque d’une règle est sa perte moyenne sur de nouvelles observations. On appelle excès de risque la différence entre ce risque et le meilleur risque accessible dans la famille choisie.

Un procédé renvoie une règle de cette famille. Sur l’ensemble des entraînements possibles, l’excès de risque vaut en moyenne au plus 0,025. Peut-on garantir qu’il ne dépasse pas 0,10 dans au moins 95 % des entraînements ?

> Essayez une loterie. Neuf fois sur dix, l’excès vaut zéro. Une fois sur dix, il vaut 0,25. Quelle promesse est tenue ?

## 2   Donner plusieurs chances au procédé

On dispose d’observations indépendantes et de même loi. On entraîne six règles sur six lots indépendants avec des tirages internes indépendants. On fige ces règles avant d’ouvrir un nouveau lot de validation.

![Six lots indépendants donnent six règles. Une même validation indépendante sert à les comparer. Le test reste fermé.](six_apprentissages_et_une_validation_independante_fr.svg)

Utilisez l’inégalité de Markov de la page 212 pour majorer le risque qu’un entraînement donne un excès supérieur à 0,05. Quelle est la probabilité maximale que les six entraînements échouent tous ?

Si chaque risque mesuré sur la validation diffère du risque réel d’au plus 0,025, que peut-on garantir pour la règle qui obtient le meilleur score de validation ?

D’après le cours de théorie de l’apprentissage de l’institut Weizmann, printemps 2015, feuille 1, problème 3.

# De la moyenne à une garantie de 95 %

## Une réussite probable peut rester insuffisante

La loterie donne bien une moyenne de 0,025. Pourtant l’excès dépasse 0,10 une fois sur dix. On n’a que 90 % de succès. Une moyenne ne suffit donc pas à établir la garantie demandée.

Notons Z l’excès de risque. Comme il est positif ou nul, l’inégalité de Markov s’applique. Pour une règle puis pour six entraînements indépendants, on obtient

$$P(Z>0{,}05)\leq\frac{0{,}025}{0{,}05}=\frac{1}{2}\qquad P(Z_1>0{,}05,\ldots,Z_6>0{,}05)\leq\frac{1}{64}.$$

## Combien d’observations pour départager les règles ?

On admet ici l’inégalité de Hoeffding. Pour une règle fixée et m pertes indépendantes de même loi dans l’intervalle de 0 à 1, la probabilité que leur moyenne s’écarte du risque de plus de a est au plus le double de l’exponentielle ci-dessous. Pour six règles figées, on additionne les bornes. R désigne le risque réel et le chapeau indique une moyenne de validation.

$$P(\max_{1\leq j\leq6}|\hat R_j-R_j|>a)\leq 12\exp(-2ma^2)$$

Avec a = 0,025, on veut que cette borne ne dépasse pas 0,025. Il suffit que m atteigne le logarithme naturel de 480 divisé par 0,00125. En arrondissant au-dessus, on obtient 4 940 observations de validation. Les six règles utilisent les mêmes observations. L’addition des bornes reste valable.

## Pourquoi paie-t-on deux écarts ?

Supposons les deux échecs évités. Une bonne règle a un excès au plus égal à 0,05. Son score de validation peut la défavoriser de 0,025. La règle retenue fait au moins aussi bien sur la validation. Son score peut à son tour la favoriser de 0,025.

$$0{,}05+0{,}025+0{,}025=0{,}10\qquad \frac{1}{64}+0{,}025<0{,}05$$

La règle choisie satisfait donc la cible avec une probabilité d’au moins 95 %. Le calcul donne un effectif suffisant. Il faut y ajouter les six lots d’apprentissage.

> Réutiliser les mêmes données pour les six entraînements compromet la première étape. Retoucher les règles après validation compromet la deuxième.
