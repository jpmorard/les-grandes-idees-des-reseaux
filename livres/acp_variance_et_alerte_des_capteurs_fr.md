# Un axe suffit-il pour douze capteurs ?

Une station résume ses mesures par un seul nombre. L’analyse en composantes principales (ACP) choisit un axe qui conserve autant de variance que possible. Suffit-il pour détecter une panne ?

## 1   Deux variations à distinguer

Voici deux variations possibles sur quatre capteurs. Pour chacune, additionnez les quatre valeurs. Quelle variation resterait invisible si la station ne transmettait que cette somme ?

![Les quatre capteurs augmentent de 1 à gauche. À droite, A augmente de 1, B diminue de 1, C et D restent fixes.](acp_quatre_capteurs_signal_commun_et_alerte_fr.svg)

## 2   Retrouvez les 90 % de la page 40

Revenons aux deux capteurs de la page 38. Chacun a une variance de 2,5. Leur covariance vaut 2. Divisez les deux mesures centrées par leur écart-type commun. Que valent maintenant les variances ? Et la covariance ?

Appliquez la matrice de covariance ainsi obtenue aux directions (1, 1) et (1, -1). Pour chaque direction, trouvez le facteur multiplicatif. Divisez le plus grand par la somme des deux. Reconnaissez-vous le résultat ?

## 3   Passez à douze capteurs

Chaque mesure est centrée et de variance 1. Chaque paire de capteurs distincts a la même corrélation positive, notée r. La matrice de covariance a donc des 1 sur la diagonale et des r partout ailleurs.

> Avec r = 0,80, conserver un seul axe suffit-il encore à garder 90 % de la variance totale ? Faites une prévision avant de calculer.

Indice. Multipliez la matrice par un vecteur dont toutes les coordonnées valent 1. Recommencez avec un vecteur dont les coordonnées ont une somme nulle.

Adapté de CentraleSupélec, mathématiques 1, filière PC, 2022, questions 32 à 35. L’alerte et les valeurs numériques prolongent le sujet.

# Ce que le premier axe conserve et efface

## Des deux mesures à la règle générale

Diviser chaque mesure par la racine de 2,5 divise variances et covariance par 2,5. On obtient deux variances de 1 et une covariance de 0,8. Pour (1, 1), chaque ligne donne 1 + 0,8. Pour (1, -1), les deux résultats sont 0,2 et -0,2. Les facteurs valent donc 1,8 et 0,2. Le premier axe conserve 1,8 sur 2, soit 90 %.

Pour n capteurs, notons I la matrice identité et J la matrice remplie de 1. La variance de la différence de deux mesures vaut 2 - 2r. Elle est positive ou nulle, donc r ne dépasse pas 1.

$$C=(1-r)I+rJ\qquad u=\frac{1}{\sqrt{n}}(1,\ldots,1)^{\top}$$

Multiplier par J donne sur chaque ligne la somme des coordonnées. Ainsi Ju vaut n fois u. Si v est orthogonal à u, la somme de ses coordonnées vaut zéro et Jv est nul. Nous avons trouvé les deux facteurs et toutes les directions.

$$Cu=[1+(n-1)r]u\qquad Cv=(1-r)v$$

## Pourquoi cet axe est-il le meilleur ?

Pour garder la même échelle, prenons un axe de longueur 1. Écrivons son vecteur a sous la forme tu + v, avec v orthogonal à u. La somme du carré de t et du carré de la norme de v vaut 1. La variance de la projection est une moyenne pondérée des deux facteurs.

$$a^{\top}Ca=t^2[1+(n-1)r]+(1-t^2)(1-r)$$

Comme r est positif, le premier facteur est le plus grand. On atteint le maximum en prenant a égal à u. La variance totale vaut n car chaque capteur a une variance de 1. La part conservée est donc

$$\frac{1+(n-1)r}{n}=r+\frac{1-r}{n}.$$

Avec douze capteurs et r = 0,80, le premier axe conserve 9,8 sur 12, soit environ 81,7 %. Plus le nombre de capteurs augmente, plus cette proportion se rapproche de 80 %.

## Retour à l’alerte

Avec quatre capteurs, la projection sur u est la somme divisée par 2. Les variations du dessin donnent donc 2 et 0. Une hausse sur A et une baisse égale sur B se compensent. La différence entre A et B, elle, augmente de 2.

> Pour détecter ce défaut, gardez aussi le contraste entre A et B. Le pourcentage de variance conservée ne dit pas si le signal utile a survécu.
