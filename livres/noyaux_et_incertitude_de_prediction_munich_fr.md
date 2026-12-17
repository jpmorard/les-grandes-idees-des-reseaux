# Une ressemblance mesure-t-elle l’incertitude ?

À la page 178, un noyau permet de calculer des produits scalaires sans ajouter explicitement la hauteur des deux anneaux. À Munich, une feuille d’exercices propose de construire des noyaux puis de les employer pour prédire une fonction.

## 1   Vérifiez la construction

Pour deux points u et v du plan, le noyau des anneaux est la somme suivante. Quelle troisième coordonnée permet de retrouver ce produit scalaire ?

$$K(u,v)=u^{\top}v+\|u\|^2\|v\|^2$$

Plus généralement, si un noyau s’obtient par produit scalaire, expliquez pourquoi on peut le multiplier par f(u) et f(v), pour toute fonction réelle f. Peut-on aussi soustraire deux noyaux sans précaution ?

## 2   Une mesure, deux endroits où prédire

Un capteur donne une lecture de 2 à la position zéro. Le signal est modélisé par un processus gaussien centré. Cela signifie qu’en tout ensemble fini de positions, les valeurs suivent ensemble une loi normale de moyenne nulle. Chaque valeur a une variance de 1. Une erreur de mesure gaussienne indépendante, centrée, ajoute une variance de 0,25.

![Une mesure vaut 2 à l’origine. À la position voisine la covariance avec l’origine vaut 0,5. Plus loin elle tend vers zéro.](noyau_gaussien_variance_pres_et_loin_du_capteur_fr.svg)

La covariance du signal en deux positions est donnée par un autre noyau, le noyau gaussien. La distance est d et la longueur caractéristique est l.

$$k(d)=\exp\left(-\frac{d^2}{2\ell^2}\right)$$

> Près du capteur, k vaut 0,5. Loin du capteur, k est presque nul. Où la mesure réduit-elle le plus notre incertitude ? Que change une longueur plus grande ?

Adapté de la feuille Kernels and Gaussian Processes, université technique de Munich, décembre 2017, exercices 1 et 2.

# Déduire une variance de la covariance

## Du produit scalaire au noyau

Ajoutez le carré de la norme comme troisième coordonnée à chaque point du plan. Le produit des deux hauteurs fournit le second terme du noyau des anneaux. Si une transformation donne déjà un produit scalaire, multiplier chaque vecteur transformé par un nombre construit un autre noyau.

$$f(u)K(u,v)f(v)=\langle f(u)\phi(u),f(v)\phi(v)\rangle$$

En revanche, le noyau nul moins le noyau constant égal à 1 donne -1 sur la diagonale. Or le carré d’une norme ne peut être négatif. Une différence de noyaux peut donc échouer.

## Utiliser la lecture pour prévoir le signal

Notons X le signal cherché et Y la lecture à l’origine. Leurs moyennes sont nulles. La variance de Y vaut 1,25 et la covariance entre X et Y vaut k, car le bruit est indépendant. Pour prévoir X par a fois Y, développons la moyenne du carré de l’erreur.

$$E[(X-aY)^2]=1-2ak+1{,}25a^2$$

La dérivée s’annule pour a égal à k divisé par 1,25. Avec ce choix, l’erreur X - aY a une covariance nulle avec Y. On utilise ici une propriété des variables conjointement gaussiennes. Une covariance nulle implique alors l’indépendance. Connaître Y ne change donc ni la moyenne ni la variance de cette erreur.

$$E[X\mid Y=2]=\frac{2k}{1{,}25}\qquad \mathrm{Var}(X\mid Y=2)=1-\frac{k^2}{1{,}25}$$

## Comparer trois positions

À l’origine, k vaut 1. La prévision vaut 1,6 et la variance restante 0,2. Pour k égal à 0,5, on prévoit 0,8 avec une variance de 0,8. Très loin, la moyenne revient vers zéro et la variance vers 1. La mesure renseigne de moins en moins.

À distance fixée non nulle, augmenter la longueur caractéristique augmente k. Le modèle étend l’influence de la mesure. L’incertitude calculée dépend donc du choix du noyau.

> Pour prédire une nouvelle lecture bruitée, ajoutez 0,25 à la variance du signal si le nouveau bruit est indépendant. Vérifiez les prévisions sur d’autres positions.
