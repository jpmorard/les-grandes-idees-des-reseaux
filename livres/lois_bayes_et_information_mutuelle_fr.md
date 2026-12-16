# Que compte la sonde ?

Une sonde envoie quatre requêtes. Chaque requête échoue avec la même probabilité p, indépendamment des autres. Son indicateur d’échec suit une loi de Bernoulli. La somme K de ces quatre indicateurs suit une loi binomiale.

![Pour quatre essais indépendants de probabilité d’échec un quart, les cinq probabilités ont pour numérateurs 81, 108, 54, 12 et 1 sur 256.](comptages_et_loi_binomiale_fr.svg)

## Construire la loi par dénombrement

Pour n essais, un ordre fixé comportant k échecs a pour probabilité le produit de k facteurs p et de n - k facteurs 1 - p. Il y a autant d’ordres que de façons de choisir les k positions. Le coefficient binomial les compte.

$$P(K=k)=\binom{n}{k} p^k(1-p)^{n-k},\qquad \mathrm{E}[K]=np$$

> Pour p = 1/4, un échec en moyenne signifie-t-il un échec à chaque série ?

**Corrigé.** La probabilité d’un seul échec vaut 4 × (1/4) × (3/4)³, soit 108/256. Les séries sans échec représentent à elles seules 81/256 des cas en probabilité.

## Si l’on compte pendant une durée fixée

Des arrivées indépendantes à taux constant peuvent se modéliser par un processus de Poisson. Pour une moyenne de m arrivées dans la fenêtre, la probabilité d’en compter k vaut

$$P(N=k)=e^{-m}\frac{m^k}{k!},\qquad k=0,1,\ldots$$

Avec m = 1, cinq événements restent possibles. Cinq échecs sur quatre essais sont impossibles. Une moyenne commune ne suffit donc pas à choisir la loi.

# Aucun échec, quel risque pour le prochain essai ?

Trois requêtes réussissent. Les échecs sont supposés indépendants conditionnellement à une même probabilité inconnue p. La vraisemblance du résultat observé D décroît de 1 à 0 lorsque p augmente.

$$L(p)=P(D\mid p)=(1-p)^3,\qquad 0\leq p\leq 1$$

Le maximum de vraisemblance est atteint en zéro. Pourtant, même pour p = 1/2, trois succès de suite ont une probabilité de 1/8. Comment exprimer l’incertitude restante ?

## Retourner la condition avec Bayes

Avant les essais, choisissons pour p une densité uniforme sur l’intervalle de 0 à 1. Ce choix accorde le même poids à deux intervalles de même longueur. Après les essais, la densité est proportionnelle au produit de la vraisemblance par la densité initiale. Il faut diviser par l’intégrale du produit pour retrouver une aire de 1.

$$\pi(p\mid D)=\frac{(1-p)^3}{\int_0^1(1-u)^3\,du}=4(1-p)^3$$

## Prédire en tenant compte de plusieurs valeurs possibles

Pour le quatrième essai, appelons T son indicateur d’échec. À p fixé, il vaut 1 avec probabilité p. Faisons la moyenne de ces probabilités avec les poids mis à jour. Pour intégrer, remplacez p par 1 - (1 - p).

$$P(T_4=1\mid D)=\int_0^1 p\,4(1-p)^3\,dp=4\left(\frac{1}{4}-\frac{1}{5}\right)=\frac{1}{5}$$

> Et si l’on avait choisi au départ la densité 2(1 - p) ?

**Corrigé.** La densité mise à jour devient 5(1 - p) puissance quatre. La probabilité prédictive vaut 1/6. Trois observations laissent au choix initial une influence visible. Une panne commune aux trois essais obligerait aussi à revoir la vraisemblance.

# Combien coûte une mauvaise probabilité ?

Un bit indique une alerte. Sa loi réelle P et la loi annoncée Q sont définies sur les mêmes issues. Gardons d’abord des probabilités strictement positives. Une issue à laquelle Q donne peu de poids coûte beaucoup en perte logarithmique.

## Séparer le hasard et l’erreur de modèle

Avec le logarithme en base deux, le coût moyen sous P s’exprime en bits. Le coût obtenu en annonçant P est son entropie H(P). En annonçant Q, on obtient l’entropie croisée H(P,Q).

$$H(P,Q)=-\sum_i p_i\log_2 q_i,\qquad H(P)=-\sum_i p_i\log_2 p_i$$

Soustraire les deux expressions fait apparaître la divergence de Kullback et Leibler, souvent notée KL.

$$H(P,Q)-H(P)=D_{\mathrm{KL}}(P\Vert Q)=\sum_i p_i\log_2\frac{p_i}{q_i}$$

## Pourquoi le surcoût ne peut-il pas être négatif ?

La fonction u - 1 - ln u décroît jusqu’à 1 puis croît, avec un minimum nul. Appliquons l’inégalité ln u au plus égale à u - 1 en prenant u égal à q divisé par p dans chaque terme.

$$-(\ln 2)\,D_{\mathrm{KL}}(P\Vert Q)\leq\sum_i p_i(q_i/p_i-1)=0$$

L’égalité impose Q = P. Quel est le surcoût si l’alerte arrive une fois sur deux et qu’on lui donne une probabilité de 0,9 ?

**Corrigé.** L’entropie vaut 1 bit. Le coût annoncé vaut -log en base deux de 0,3, environ 1,737 bit. Le surcoût vaut 0,737 bit. Si Q attribue zéro à un événement possible, le coût devient infini. La divergence peut changer en échangeant les lois. Elle ne définit donc pas une distance.

# Deux indices inutiles séparément

Deux capteurs envoient des bits A et B indépendants et équilibrés. Une alerte Y vaut 1 exactement quand les bits diffèrent. On appelle cette opération le « ou exclusif », souvent écrit XOR.

## Construire les quatre cas

Les couples 00, 01, 10 et 11 ont chacun une probabilité de 1/4. Les alertes correspondantes valent 0, 1, 1 et 0. La moitié des cas déclenchent une alerte. L’entropie de Y vaut donc un bit.

Si l’on connaît A, il reste deux lignes équiprobables. Dans chaque paire, Y vaut une fois 0 et une fois 1. L’entropie conditionnelle est la moyenne des entropies obtenues une fois l’indice révélé.

$$H(Y\mid A)=\sum_a P(A=a)H(Y\mid A=a)=1$$

## Mesurer le gain d’information

L’information mutuelle mesure la diminution moyenne d’incertitude sur Y après observation d’une variable X. C’est aussi la divergence entre la loi jointe et le produit des lois marginales.

$$I(X;Y)=H(Y)-H(Y\mid X)=\sum_{x,y}p(x,y)\log_2\frac{p(x,y)}{p(x)p(y)}$$

Pour retrouver la somme, écrivez chaque différence de logarithmes comme le logarithme d’un rapport, puis remplacez p(y sachant x) par p(x,y) divisé par p(x). Les couples impossibles contribuent pour zéro.

> Que garde une procédure qui élimine toute variable sans information individuelle sur Y ?

**Corrigé.** L’information apportée par A est nulle. Par symétrie, celle de B aussi. La procédure élimine donc les deux. Ensemble, ils déterminent Y et ramènent l’entropie conditionnelle à zéro. Leur information commune sur Y atteint un bit. Un filtre appliqué colonne par colonne peut supprimer l’interaction recherchée.
