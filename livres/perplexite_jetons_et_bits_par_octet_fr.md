# Deux perplexités pour le même message

Deux modèles doivent transmettre le texte ABCD. Les quatre lettres occupent quatre octets dans le codage choisi. Pour isoler l’effet du découpage, on connaît la longueur du message. Les deux modèles utilisent des découpages déterministes et réversibles, sans marque supplémentaire de fin de texte.

## 1   Combien de bits pour ABCD ?

A lit deux jetons de deux lettres, B quatre jetons d’une lettre. Chaque nombre de la figure est la probabilité du jeton effectivement lu, sachant les jetons précédents. Calculez la probabilité de la suite dans chaque modèle.

![A attribue un quart à chacun des deux jetons AB et CD. B attribue un demi à chacune des quatre lettres.](deux_decoupages_un_texte_meme_probabilite_fr.svg)

La surprise d’un événement de probabilité p se mesure ici par l’opposé de son logarithme en base 2. Un événement de probabilité 1/2 coûte ainsi un bit idéal. Calculez le coût du texte entier par les deux chemins. Retrouvez-le en ajoutant les coûts des jetons.

## 2   Que mesure la perplexité ?

Appelez H le coût moyen en bits par jeton et N le nombre de jetons. La perplexité est le nombre de choix équiprobables qui donnerait ce même coût moyen.

$$H=-\frac{1}{N}\log_2 P(\mathrm{suite})\qquad \mathrm{PP}=2^H$$

Quel modèle donne la plus petite perplexité ? Lequel attribue la plus grande probabilité au message ? Pour comparer la dépense sur ce même texte, divisez les deux coûts totaux par le nombre d’octets du texte initial.

## 3   Cherchez une inversion

B attribue maintenant 1/4 à la dernière lettre au lieu de 1/2. Les trois premières probabilités restent inchangées. Est-il possible d’obtenir à la fois une perplexité plus petite et un coût total plus grand que celui de A ?

> Avant de comparer deux nombres, relisez le nom de l’unité au dénominateur.

# Du jeton à l’octet

## Le coût s’additionne

Les probabilités conditionnelles se multiplient. Cette décomposition reste valable lorsque la lettre suivante dépend des précédentes.

$$P_A=\frac{1}{4}\times\frac{1}{4}=\frac{1}{16}\qquad P_B=\left(\frac{1}{2}\right)^4=\frac{1}{16}$$

Les deux représentations coûtent quatre bits idéaux. Pour A, on paie deux bits deux fois. Pour B, on paie un bit quatre fois. La somme des surprises donne le coût du message car le logarithme transforme un produit en somme.

## Le dénominateur change

A dépense deux bits par jeton. Sa perplexité vaut 4. B dépense un bit par jeton. Sa perplexité vaut 2. Notons M le nombre d’octets dans la formule suivante. Cette différence est compatible avec un coût identique de 1 bit par octet du texte d’origine.

$$\mathrm{bits\ par\ octet}=\frac{N\log_2(\mathrm{PP})}{M}$$

Dans un modèle uniforme sur quatre choix, chacun a pour probabilité 1/4 et la perplexité vaut 4. Pour une loi non uniforme, la perplexité résume le coût moyen. Elle peut prendre une valeur non entière.

## Le classement s’inverse

Après modification, B paie un bit de plus sur la dernière lettre. Sa probabilité totale tombe à 1/32. Le coût monte à cinq bits, soit 1,25 bit par octet, contre 1 pour A. Pourtant la perplexité de B reste plus petite.

$$\mathrm{PP}_B=2^{5/4}\simeq 2{,}38<4$$

Pour comparer des modèles, prenez le même texte de test, le même encodage en octets et les mêmes conventions de contexte et de fin de message. Sur plusieurs textes, additionnez les bits avant de diviser par le nombre total d’octets.

> Ce coût idéal ne compte ni l’en-tête du fichier ni le modèle. Il ne mesure pas non plus la véracité des phrases produites.
