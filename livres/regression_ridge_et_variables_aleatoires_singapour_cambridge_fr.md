# Ajouter des variables pour calmer le bruit ?

À la page 198, un canal de gain s = 0,01 fournit une lecture t = 0,01. La division donne 1. Avec une pénalité de 0,0001, la régression ridge donne 0,5. Peut-on retrouver ce résultat en ajustant exactement la lecture ?

## 1   Singapour · Quand l’ajustement apprend le bruit

Supposez que la valeur réelle soit 1. Le capteur ajoute à la lecture un bruit de -0,01 ou de 0,01 à chances égales. Les deux lectures possibles sont donc 0 et 0,02. Comparez deux méthodes pour estimer la valeur réelle.

La première divise la lecture par le gain. La seconde divise le résultat par deux. Pour chacune, calculez le biais, la variance et la moyenne des erreurs au carré. Recommencez si la valeur réelle est 3.

## 2   Cambridge · Deux colonnes supplémentaires

Reprenons la lecture fixe t = 0,01. Ajoutons deux colonnes de valeurs 0,006 et 0,008. Au lieu d’un coefficient, nous en avons trois. Les deux solutions dessinées reproduisent exactement la lecture.

![Deux triplets de coefficients reproduisent 0,01. Comparez la somme de leurs carrés.](regression_ridge_deux_solutions_exactes_fr.svg)

> Laquelle a la plus petite norme ? Montrez qu’aucune autre solution exacte ne fait mieux. Le premier coefficient vous rappelle-t-il quelque chose ?

Indice. Décomposez le vecteur des coefficients en une partie parallèle à la ligne des trois mesures et une partie perpendiculaire.

Le cas du capteur s’inspire du cours CS5339 de la National University of Singapore et du Mathematical Tripos, Part III, Cambridge, juin 2025, épreuve 205, question 5.

# Deux chemins vers la pénalisation ridge

## Le prix d’un biais

Si la valeur réelle est 1, la division directe donne 0 ou 2. Sa moyenne vaut 1, sa variance 1 et son erreur quadratique moyenne 1. En divisant encore par deux, on obtient 0 ou 1. Le biais vaut -0,5 et la variance 0,25. Le risque, somme de la variance et du biais au carré, descend à 0,5.

Si la valeur réelle est 3, les deux lectures valent 0,02 et 0,04. La division donne 2 ou 4 et le risque reste égal à 1. En réduisant les estimations de moitié, on obtient 1 ou 2. Les erreurs au carré sont 4 et 1. Le risque monte à 2,5. Le même réglage peut donc aider ou nuire.

## L’ajustement exact de plus petite norme

Notons a le vecteur des trois mesures et b celui des coefficients. Pour que leur produit scalaire vaille t, la composante de b parallèle à a est imposée. Toute composante orthogonale augmente la norme au carré sans changer le produit. Par Pythagore, le minimum est donc unique.

$$a=(s,w_1,w_2)^{\top}\qquad b=\frac{t}{\|a\|^2}a\qquad b_1=\frac{st}{s^2+w_1^2+w_2^2}$$

Les deux solutions ont pour normes au carré 1 et 0,5. La seconde est parallèle à a. Les deux colonnes ajoutées ont une somme de carrés de 0,0001. Le premier coefficient vaut 0,5, comme en page 198. Il faut aussi les deux autres pour reproduire exactement la lecture.

## Et si l’on tirait les colonnes au hasard ?

Prenons une suite de variables indépendantes de loi normale centrée réduite. Pour d colonnes, multiplions les d premières par la racine de la pénalité divisée par la racine de d. La loi des grands nombres donne, presque sûrement,

$$w_j=\sqrt{\lambda/d}\,Z_j\qquad \sum_{j=1}^d w_j^2=\lambda\,\frac{1}{d}\sum_{j=1}^d Z_j^2\longrightarrow\lambda.$$

Ainsi le premier coefficient tend vers celui de la régression ridge. Avec une variance individuelle positive fixe, la somme diverge et ce coefficient tend vers zéro.

> Le notebook démontre le résultat pour plusieurs observations. Il concerne les coefficients d’origine. La qualité des prévisions reste à mesurer.
