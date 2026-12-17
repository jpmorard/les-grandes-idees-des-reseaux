# Deux machines, un pas dans le mauvais sens ?

Deux machines entraînent ensemble un modèle qui prédit une valeur constante. Elles reçoivent le même paramètre et traitent des lots de tailles différentes. La première traite une observation de valeur 4. La seconde en traite trois de valeur -2 chacune.

## 1   Faites le calcul sur une seule machine

La perte par observation est la moitié du carré de l’écart entre la prévision et la valeur observée. Le paramètre de départ vaut zéro. Calculez la dérivée de chaque perte au départ, puis la moyenne des quatre dérivées.

$$L(\theta,y)=\frac{1}{2}(\theta-y)^2$$

## 2   Partagez les observations

Chaque machine envoie la moyenne de ses propres dérivées, appelée gradient local. L’ordinateur qui les reçoit prend la moyenne des deux nombres.

![La machine A traite une observation de valeur 4. La machine B traite trois observations de valeur -2. Chacune envoie une moyenne.](gradients_de_deux_lots_de_tailles_differentes_fr.svg)

Avec un pas d’apprentissage de 0,2, soustrayez du paramètre le produit du pas et du gradient. Faites-le une fois avec le calcul global et une fois avec la moyenne des deux machines. Les deux valeurs obtenues sont-elles du même côté de zéro ?

> Le calcul distribué devait accélérer le même apprentissage. Quelle information a disparu dans les messages des machines ?

## 3   Vérifiez le coût

Calculez la moyenne des quatre pertes avant la mise à jour et après chacun des deux pas proposés. Quelle modification des messages permet de retrouver exactement le calcul sur une seule machine ?

Exemple original inspiré de la séquence de l’IDRIS pour FIDLE sur le calcul distribué et de la formation sur l’entraînement de modèles sur Jean Zay.

[FIDLE · Calcul distribué](https://fidle.cnrs.fr/w3/archives/2022-2023/17-passer-a-la-vitesse-superieure-l.html) · [Vidéo à 1 h 35 min 19 s](https://www.youtube.com/watch?v=AWdyVhnQKa4&t=5719s) · [TP sur Jean Zay](https://github.com/idriscnrs/dlojz_tp/tree/main/Jour2/1.2.tp_distributed_data_parallel)

# Rendre à chaque observation son poids

## La référence sur les quatre observations

La dérivée de la perte est la prévision moins la valeur observée. Au départ, les quatre dérivées valent -4, 2, 2 et 2. Leur moyenne vaut 0,5. Avec le pas choisi, la prévision passe de 0 à -0,1. Ce déplacement la rapproche de la moyenne des cibles, qui vaut -0,5.

## La moyenne des deux machines

La première machine envoie -4 et la seconde 2. Leur moyenne vaut -1. En soustrayant une quantité négative, on avance vers 0,2. La première observation a reçu la moitié du poids total. Chacune des trois autres n’en reçoit qu’un sixième.

$$g_{\mathrm{machines}}=\frac{-4+2}{2}=-1\qquad g_{\mathrm{exemples}}=\frac{1(-4)+3(2)}{4}=0{,}5$$

Vérifions la conséquence sur le critère annoncé, la perte moyenne par observation. Le facteur 8 au dénominateur vient du demi-carré et des quatre observations.

$$J(\theta)=\frac{(\theta-4)^2+3(\theta+2)^2}{8}$$

Au départ, J vaut 3,5. Après le pas global, il descend à 3,455. Après le pas fondé sur la moyenne des machines, il monte à 3,62.

## Comment répartir le calcul ?

Chaque machine peut envoyer la somme des gradients et son effectif. On additionne les sommes et on divise par le nombre total d’observations. Si la machine i envoie sa moyenne et son effectif, on reconstitue la somme par multiplication.

$$g=\frac{\sum_i n_i g_i}{\sum_i n_i}$$

La formule suppose que les gradients sont évalués au même paramètre et que chaque observation doit peser autant. Avec des effectifs identiques, la moyenne simple des moyennes convient. Si l’on veut donner le même poids à chaque site, c’est le critère à minimiser qui change.

> Avant de comparer les durées, vérifiez un pas complet sur les mêmes données. Le notebook simule deux lots et contrôle le calcul sans mesurer de vitesse.
