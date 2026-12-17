# Un retard de 1 ms ou de 90 ms ?

Un service répondait toujours en 10 ms. Après un changement, il répond toujours en 11 ms dans le scénario A et en 100 ms dans le scénario B. Comment mesurer la taille du changement ?

## 1   Le zéro dans le logarithme

Page 209, la divergence de Kullback-Leibler compare des probabilités. Notons P la loi initiale, Q la loi nouvelle. Pour chaque délai auquel P attribue une masse positive, on calcule le terme suivant.

$$P(x)\log_2\frac{P(x)}{Q(x)}$$

Que devient ce terme pour x égal à 10 quand Q(10) tend vers zéro ? Dans A et B, quelle probabilité Q donne-t-elle à 10 ? Peut-on encore ordonner les deux changements avec cette divergence ?

## 2   Remplacer des probabilités par des trajets

Imaginez une unité de sable à déplacer sur un axe gradué en millisecondes. Déplacer une masse m de la position x à la position y coûte m fois la distance entre x et y. La distance de Wasserstein d’ordre un est le coût total minimal pour passer d’une répartition à l’autre.

![Deux demi-masses partent de 10 et 40 ms pour atteindre 11 et 50 ms. Les trajets croisés inversent l’ordre.](transport_de_deux_masses_sur_un_axe_des_delais_fr.svg)

Revenez d’abord aux scénarios A et B avec une seule masse. Puis passez à la figure. Comparez les coûts des deux appariements quand chaque point porte la moitié de la masse. Que se passe-t-il si on partage une masse entre les deux destinations ?

## 3   Deux moyennes égales

Une moitié des requêtes prend 10 ms et l’autre 40 ms. Le nouveau service répond toujours en 25 ms. Comparez la moyenne avant et après. Combien coûte le déplacement ?

> Notez l’unité du résultat. Serait-il dix fois plus grand si toutes les durées étaient multipliées par dix ?

# Mesurer ce qui a bougé

## Une surprise infinie dans les deux cas

Le délai 10 a pour probabilité 1 sous P et 0 sous les deux lois nouvelles. L’opposé du logarithme de Q(10) augmente sans borne lorsque Q(10) tend vers zéro. Par convention, la divergence de P vers Q vaut ici plus l’infini dans les deux cas. Elle repère une impossibilité sous Q.

Pour déplacer toute la masse de 10 à 11, il faut parcourir 1 ms. Pour la déplacer de 10 à 100, il faut parcourir 90 ms. La distance de Wasserstein utilise la géométrie donnée aux valeurs.

## Deux demi-masses

Dans l’ordre, la première parcourt 1 ms et la seconde 10 ms. En croisant les trajets, la première parcourt 40 ms et la seconde 29 ms.

$$C_1=\frac{1+10}{2}=5{,}5\qquad C_2=\frac{40+29}{2}=34{,}5$$

Pourquoi un partage plus fin ne ferait-il pas mieux ? Notons t la fraction de la première demi-masse envoyée de 10 à 11. Pour remplir exactement les deux destinations, la même fraction de la seconde doit aller de 40 à 50. Tout le reste suit les trajets croisés.

$$C(t)=5{,}5t+34{,}5(1-t)=34{,}5-29t\qquad 0\leq t\leq1$$

Le coût décroît avec t. Le minimum est atteint pour t égal à 1 et vaut 5,5 ms.

## Même moyenne, autre service

La moyenne initiale vaut 25 ms. La nouvelle aussi. Pourtant, pour concentrer la masse à 25, chaque moitié parcourt 15 ms. La distance vaut 15 ms. Le service a perdu sa dispersion.

Multiplier toutes les durées par dix multiplie chaque trajet et le coût minimal par dix. Pour des catégories sans ordre naturel, il faudrait d’abord justifier le coût d’un déplacement entre catégories.

> La divergence répond à une question sur les probabilités attribuées. Le transport répond à une question sur les distances entre les valeurs.
