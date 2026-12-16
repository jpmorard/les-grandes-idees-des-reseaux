# Deux anneaux qu’aucune droite ne sépare

Un récepteur fournit deux composantes x et y d’un signal, dans la même unité normalisée. On veut distinguer deux niveaux d’amplitude, quelle que soit la phase. Prenons huit mesures fictives. Les disques indiquent le niveau faible, les losanges le niveau fort.

![Quatre disques à une unité du centre et quatre losanges à trois unités. Les segments de chaque classe passent par le centre.](svm_anneaux_non_separables_fr.svg)

## Essayez avec une règle

Posez une règle sur le dessin. Peut-on mettre tous les disques d’un côté et tous les losanges de l’autre ? Une machine à vecteurs de support (SVM, de l’anglais Support Vector Machine) cherche à maximiser la marge entre les classes. Avec deux entrées et un SVM linéaire, la frontière est une droite.

## Prouver que la règle ne suffit pas

Considérez les disques (-1, 0) et (1, 0), puis les losanges (0, -3) et (0, 3). Où se trouve le milieu de chaque paire ?

**Corrigé.** Les deux milieux sont à l’origine. Si les deux disques sont strictement du même côté d’une droite, leur milieu aussi. Les deux losanges imposeraient au même point de se trouver de l’autre côté. C’est impossible.

Le « ou exclusif » de la page 76 posait déjà ce problème. Ici, quelle quantité reste la même lorsqu’un point tourne autour de l’origine ?

# Une coordonnée pour faire apparaître la marge

Conservons x et y, puis ajoutons une hauteur z égale au carré de la distance au centre. Cette troisième coordonnée se calcule avec les deux premières. Le récepteur n’a besoin d’aucun capteur supplémentaire.

> F(x, y) = (x, y, x² + y²)

![Les huit points montent à deux hauteurs, 1 et 9. Un plan horizontal les sépare à la hauteur 5.](svm_plan_troisieme_dimension_fr.svg)

## Du dessin au calcul

Le disque (0, 1) monte à z = 1 et le losange (-3, 0) à z = 9. Le plan z = 5 laisse chaque classe à quatre unités. Cette distance au point le plus proche est la demi-largeur de la bande vide. Les points qui fixent ses bords sont les vecteurs de support.

## Pourquoi choisir 5 plutôt que 3 ?

Pour une hauteur h comprise entre 1 et 9, calculez le plus petit des deux écarts. Un plan incliné pourrait-il faire mieux ?

**Corrigé.** À 3, les écarts valent 2 et 6. À 5, ils valent 4 et 4. Les centres des deux groupes sont distants de 8. Chaque centre est la moyenne des points de sa classe et reste au moins aussi loin du plan que le point le plus proche. La bande ne peut donc dépasser 8. Le plan horizontal atteint cette limite.

# Du plan au cercle de décision

Revenons aux coordonnées du récepteur. Chaque point relevé vérifie z = x² + y². Sur la frontière, z vaut aussi 5. En éliminant z, on retrouve un cercle centré sur l’origine, de rayon racine carrée de 5, soit environ 2,24.

![Les cercles de rayons 1 et 3 encadrent la frontière de rayon racine de 5. Deux nouvelles mesures sont situées de part et d’autre.](svm_marge_et_cercle_fr.svg)

## Deux classes et un cas limite

Pour classer un point, calculez le score x² + y² - 5. Un score négatif désigne le niveau faible, un score positif le niveau fort. Que prédit le modèle pour A = (1, 1), B = (2, 2) et pour le point (1, 2) ?

**Corrigé.** A donne 2 - 5 = -3 et B donne 8 - 5 = 3. Le dernier point donne zéro. Il est sur la frontière. Il faut prévoir une règle pour les égalités, par exemple demander une nouvelle mesure.

## Deux cercles qui classent différemment

Dans l’espace initial, le milieu des rayons est 2. La marge a été maximisée dans l’espace transformé, où le milieu des hauteurs est 5. Un signal d’amplitude 2,1 est au-delà du premier cercle, mais son carré vaut 4,41. Notre SVM le classe donc au niveau faible.

Avec du bruit, un SVM à marge souple peut tolérer des points dans la bande et des erreurs de classe. Augmenter le paramètre C rend ces écarts plus coûteux. Réglez-le sur validation et gardez un test indépendant.

# L’astuce du noyau

L’astuce du noyau, appelée kernel trick en anglais, repose sur une identité. Peut-on obtenir les mêmes produits scalaires sans fabriquer les vecteurs à trois coordonnées ? Pour deux entrées u et v, notons u · v la somme des produits des coordonnées de même rang.

> K(u, v) = F(u) · F(v) = u · v + (u · u) × (v · v)

![Le produit scalaire en trois dimensions et le calcul du noyau à partir des entrées donnent tous deux 9.](svm_produit_scalaire_noyau_fr.svg)

## Calculer une ressemblance

Prenez u = (1, 0) et v = (0, 3). Calculez le produit dans l’espace transformé, puis le noyau K dans le plan.

**Corrigé.** F(u) = (1, 0, 1) et F(v) = (0, 3, 9). Leur produit vaut 9. Avec les entrées seules, u · v = 0, u · u = 1 et v · v = 9. On retrouve 0 + 1 × 9 = 9.

## Ce que le SVM apprend

Dans sa formulation duale, le SVM utilise ces produits pour ajuster ses poids. Pour classer v, il additionne les valeurs K(u, v) pondérées par les coefficients signés des vecteurs de support u, puis ajoute une constante. Le signe donne la classe. Le noyau décrit la représentation choisie. Les poids dépendent des exemples.

Ici, calculer z directement est simple. D’autres noyaux correspondent à des espaces de très grande dimension, parfois infinie. Pour huit observations, la matrice complète des produits contient 8 × 8 = 64 nombres. Doubler l’effectif en demanderait 256.

[Documentation de scikit-learn · SVM, formulation duale et noyaux](https://scikit-learn.org/stable/modules/svm.html)
