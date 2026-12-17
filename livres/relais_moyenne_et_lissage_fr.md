# Quatre ou cinq relais, est-ce la même histoire ?

Un réseau doit estimer la température moyenne de ses capteurs. Chaque relais commence avec sa propre mesure. À chaque tour, il remplace sa valeur par la moyenne des deux valeurs voisines. Tous lisent les anciennes valeurs avant d’écrire les nouvelles.

![Dans le sens des aiguilles d’une montre, les mesures en degrés sont 0, 4, 0, 4 sur le premier anneau et 0, 4, 0, 4, 2 sur le second.](quatre_et_cinq_relais_en_anneau_fr.svg)

## 1   Faites deux tours sur papier

À quatre, A lit D et B. À cinq, il lit E et B. Recopiez les deux listes dans l’ordre des lettres. Écrivez chaque tour sur une nouvelle ligne. Que remarquez-vous à propos de la moyenne ? Et de l’écart entre le maximum et le minimum ?

## 2   Que peut-on prédire au centième tour ?

Dans les deux cas, on a commencé avec une moyenne de 2 degrés. Le cinquième relais arrive précisément avec cette valeur. Sa présence peut-elle changer le sort des quatre autres ? Expliquez ce que fait l’anneau à quatre. Pour celui à cinq, formulez une conjecture.

## 3   Cherchez ce que deux relais ont en commun

Notez la valeur du relais i au tour t comme ci-dessous. Les indices font le tour de l’anneau. Développez la formule une seconde fois pour remonter de deux tours.

$$x_i(t+1)=\frac{x_{i-1}(t)+x_{i+1}(t)}{2}$$

À cinq, combien de positions de départ distinctes contribuent au résultat ? Deux relais peuvent-ils dépendre de groupes complètement disjoints ?

> Avant de tourner la page, changez de mission. Si vous deviez localiser les deux points les plus chauds, auriez-vous intérêt à multiplier les tours ?

Le problème des cinq valeurs vient de Purdue, automne 2014, problème 5. Nous ajoutons l’anneau à quatre et la question de la localisation.

# Pourquoi le cinquième relais change tout

## Une moyenne fixe suffit-elle ?

Chaque mesure contribue pour moitié à chacun de ses deux voisins. La somme reste donc fixe, et la moyenne aussi. À quatre, les listes (0, 4, 0, 4) et (4, 0, 4, 0) alternent. Au tour 100, on retrouve la première. À cinq, les deux premiers tours donnent (3, 0, 4, 1, 2) puis (1, 7/2, 1/2, 3, 2). L’écart passe de 4 à 4 puis à 3.

## Preuve élémentaire pour cinq valeurs quelconques

$$x_i(t+2)=\frac{x_{i-2}(t)+2x_i(t)+x_{i+2}(t)}{4}$$

Chaque relais reçoit ainsi les contributions de trois positions distinctes parmi cinq. Deux groupes de trois se recoupent forcément, car six places seraient nécessaires pour les séparer. Retirons aux deux résultats un quart de la même valeur commune. Leur différence ne change pas.

Si m et M sont les extrêmes au tour t, chaque reste est compris entre 3m/4 et 3M/4. Ainsi, en deux tours, l’écart E entre les extrêmes perd au moins un quart de sa valeur.

$$E_{t+2}\leq\frac{3}{4} E_t \qquad E_{100}\leq 4\left(\frac{3}{4}\right)^{50}<0{,}000003$$

Les écarts des tours pairs et impairs tendent vers zéro. La moyenne reste entre les extrêmes. Chaque relais tend donc vers elle. À quatre, les deux positions à distance deux se confondent et l’argument échoue.

## Autre preuve avec la matrice de voisinage

Soit P la matrice qui prend la moyenne des voisins. À cinq, sur quatre chemins de deux pas, deux reviennent au départ. Ajoutons les voisins et retirons une copie du départ. Chaque position compte alors une fois. Avec I l’identité et J la matrice remplie de 1, on obtient

$$4P^2+2P-I=J.$$

Retirons la moyenne à chaque mesure. Le vecteur centré est de somme nulle, donc J l’annule. P préserve ce sous-espace et y admet une base orthonormée de vecteurs propres car elle est symétrique. Sur chacun, la relation donne

$$4\lambda^2+2\lambda-1=0,\qquad \lambda=\frac{-1\pm\sqrt{5}}{4}.$$

Les deux modules sont inférieurs à 1. Chaque composante centrée tend donc vers zéro. À quatre, le vecteur (-1, 1, -1, 1) a pour valeur propre -1. Il change de signe à chaque tour.

> Dès le tour 19, les cinq températures arrondies au dixième affichent 2,0 °C. On connaît la moyenne, mais où étaient les deux points chauds ? Cette perte de contraste illustre le surlissage qui peut toucher les réseaux de neurones sur graphes.
