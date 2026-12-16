# Combien de flux différents ?

Une sonde reçoit les identifiants A, B, A, C, B, A. Compter les arrivées donne six. Compter les identifiants distincts donne trois. Cette seconde quantité s’appelle la cardinalité. On peut conserver un ensemble des identifiants déjà vus. Que faire quand il ne tient plus en mémoire ?

![Trois identifiants donnent trois empreintes. Le retour de A reproduit la même suite de bits et le même rang.](hyperloglog_zeros_initiaux_fr.svg)

## Un indice dans les premiers bits

Une fonction de hachage transforme un identifiant en une suite de bits. À entrée identique, la suite est identique. Pour des entrées distinctes, on la modélise ici par des tirages indépendants de bits équilibrés. Plus le début comporte de zéros, plus l’événement est rare.

> Quelle est la probabilité qu’une empreinte commence par au moins cinq zéros ?

**Corrigé.** Il faut cinq zéros successifs. On obtient (1/2)<sup>5</sup>, soit 1/32. Sur 32 identifiants distincts, la probabilité d’en rencontrer au moins un de ce type vaut 1 - (31/32)<sup>32</sup>, environ 64 %. Répéter 32 fois le même identifiant ne donne qu’une chance sur 32.

## Une observation fragile

Un début exceptionnel peut apparaître dès le premier essai. Pour limiter son influence, HyperLogLog répartit les identifiants entre plusieurs groupes et conserve une information par groupe.

[Flajolet, Fusy, Gandouet et Meunier · HyperLogLog, principe du comptage, p. 1 à 3](https://fred-meunier.github.io/FlFuGaMe07.pdf#page=1)

# À la main avec quatre registres

Un registre est ici une case qui retient un maximum. Les quatre cases démarrent à zéro. Utilisons les deux premiers bits de chaque empreinte comme adresse, de 00 à 11. Dans les bits restants, le rang est la position du premier 1 en comptant à partir de 1.

![Deux bits choisissent le registre. A donne le rang 2, B le rang 4 dans la même case, C le rang 1 dans une autre.](hyperloglog_registres_fr.svg)

## Suivre une mise à jour

L’empreinte de A commence par 01 puis 01. L’adresse est 01 et le rang vaut 2. B commence par 01 puis 0001. Il remplace donc 2 par 4 dans cette même case.

> À l’adresse choisie, conserver le maximum de l’ancien contenu et du rang.

Que se passe-t-il si A revient, puis si C arrive avec 10 suivi de 1 ? Écrivez les cases dans l’ordre 00, 01, 10, 11.

**Corrigé.** Le second passage de A propose 2, inférieur à 4. La case reste à 4. C place 1 dans la case 10. Les quatre registres contiennent maintenant (0, 4, 1, 0). En inversant l’ordre des arrivées, on obtient les mêmes maxima.

## Ce que les cases oublient

Un quatrième identifiant D aurait l’adresse 01 et le rang 3. Son arrivée changerait-elle un registre ? La cardinalité exacte passerait de trois à quatre, mais les cases resteraient identiques. Ce petit dessin explique la mise à jour. Pour estimer un effectif, nous utiliserons au moins seize cases.

# Transformer les maxima en estimation

Avec m registres, notons R le contenu d’une case. Chacune apporte à la somme S un terme égal à l’inverse de 2 élevé à la puissance R. Ainsi, un registre exceptionnellement grand fournit un terme voisin de zéro. La moyenne harmonique des m puissances de deux vaut m / S. On la multiplie par m et par une constante a.

> Estimation brute E = a × m² / S, avec S = somme des termes 1 / 2<sup>R</sup>

![Seize cases par groupes de quatre donnent quatre contributions à la somme, de 1 à 0,125.](hyperloglog_estimation_fr.svg)

## Refaire le calcul

La constante a corrige un biais statistique. Pour 16 cases, elle vaut 0,673. Les valeurs 2, 3, 4 et 5 apparaissent chacune quatre fois. Calculez S puis E.

**Corrigé.** On ajoute 4/4 + 4/8 + 4/16 + 4/32 = 1,875. L’estimation brute vaut 0,673 × 256 / 1,875 = 91,89 environ. On annoncerait près de 92 identifiants distincts. Le contenu des registres ne donne pas le compte exact.

## Quand beaucoup de cases restent vides

Si tout est vide, la formule brute donne déjà 0,673 × 16. L’article corrige les petits effectifs quand E ne dépasse pas 2,5 × m et qu’il reste V cases vides. La correction vaut m × ln(m/V), où ln est le logarithme naturel. Pour V = m, on retrouve zéro.

Essayez avec 12 cases vides sur 16. Le calcul donne 16 × ln(16/12), soit environ 4,60. Les quatre cases occupées peuvent avoir reçu plus de quatre identifiants distincts en tout.

[Flajolet et al. · Algorithme HyperLogLog et correction des petits effectifs, p. 14](https://fred-meunier.github.io/FlFuGaMe07.pdf#page=14)

# Deux sites voient parfois les mêmes flux

Un site a vu 800 flux, l’autre 600. Dans notre essai, 200 ont traversé les deux sites. Leur union contient 800 + 600 - 200 = 1 200 flux distincts. Comment fusionner les résumés sans transmettre les identifiants ?

![Deux séries de quatre registres donnent leur maximum case par case. Quadrupler le nombre de cases divise par deux l’erreur type relative.](hyperloglog_union_et_memoire_fr.svg)

## Un maximum par case

Employez les mêmes identifiants, la même fonction de hachage et le même découpage des bits. Pour chaque case, le plus grand rang de l’union est le maximum des deux maxima locaux. On obtient exactement les registres d’un traitement commun. L’effectif déduit reste une estimation.

## Quel gain de précision pour quelle mémoire ?

Pour une cardinalité assez grande et un hachage convenable, l’erreur type relative est voisine de 1,04 divisé par la racine carrée de m. Que gagne-t-on en passant de 1 024 registres à 4 096 ? Combien d’octets faut-il si chaque registre occupe six bits ?

**Corrigé.** Les racines valent 32 et 64. L’erreur type passe de 3,25 % à 1,625 %. Les registres compactés passent de 768 à 3 072 octets, hors métadonnées. Cette dispersion ne garantit aucune erreur maximale sur un essai isolé.

Dans le notebook, changez le hachage entre les essais. Sur 32 essais de 20 000 identifiants, les écarts-types observés des erreurs relatives sont de 3,08 % et 1,60 %. Les deux sites doivent employer le même hachage au cours d’un essai.

[Flajolet et al. · HyperLogLog, erreur type relative, résumé](https://fred-meunier.github.io/FlFuGaMe07.pdf#page=1)
