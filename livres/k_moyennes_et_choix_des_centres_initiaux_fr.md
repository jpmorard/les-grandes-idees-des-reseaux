# Deux départs, deux classements ?

Un réseau livre six paquets en 1, 2, 6, 7, 13 et 14 millisecondes. Nous voulons décrire ces délais par deux valeurs, une par groupe. Où placeriez-vous la coupure ? Faites un choix avant d’essayer l’algorithme.

## 1   Groupez les délais

La méthode des k-moyennes alterne deux opérations. Rattachez chaque délai au centre le plus proche. Remplacez ensuite chaque centre par la moyenne des délais de son groupe. Ici k vaut 2. En cas d’égalité, choisissez le centre de gauche.

![Les six mêmes délais sur deux droites graduées. Les centres de départ sont 1 et 6 pour A, puis 6 et 13 pour B.](six_delais_deux_departs_des_k_moyennes_fr.svg)

Les deux centres sont à égale distance du milieu qui les sépare. Pour chaque départ, calculez ce milieu et répartissez les six délais. Recalculez les centres. Si vous déplacez la frontière à leur nouveau milieu, un délai change-t-il de groupe ?

## 2   Mesurez ce que coûte chaque découpage

Un délai de 7 représenté par un centre de 10 ajoute 9 au coût, car l’écart est de 3 millisecondes et nous le mettons au carré. Additionnez ces coûts pour les six délais. L’unité obtenue est la milliseconde au carré.

> Dans les deux essais, les groupes finissent par rester fixes. Suffit-il de constater que plus rien ne bouge pour choisir le meilleur résultat ?

## 3   Cherchez une preuve

Avec deux centres sur une droite, combien de coupures entre délais consécutifs donnent deux groupes non vides ? Comparez-les pour savoir si l’un des deux départs a conduit au meilleur coût possible.

D’après le cours d’intelligence artificielle de la classe de MPI du lycée Fermat, exercice 3.6. Les six délais et la recherche du minimum global sont proposés ici.

# Un résultat stable peut coûter presque le double

## Suivre les deux départs

Avec 1 et 6, la frontière vaut 3,5. À gauche, 1 et 2 donnent une moyenne de 1,5. À droite, 6, 7, 13 et 14 donnent 10. La nouvelle frontière vaut 5,75. Elle reste entre 2 et 6. Aucun délai ne change de groupe.

$$J_A=0{,}25+0{,}25+16+9+9+16=50{,}5$$

Avec 6 et 13, la frontière vaut 9,5. Les quatre premiers délais ont pour moyenne 4. Les deux derniers ont pour moyenne 13,5. La nouvelle frontière, à 8,75, reste entre 7 et 13.

$$J_B=9+4+4+9+0{,}25+0{,}25=26{,}5$$

## Pourquoi les deux étapes peuvent-elles s’arrêter là ?

À centres fixés, chaque délai choisit la plus petite contribution possible. À groupe fixé, la moyenne minimise le coût. Pour le voir, notons m la moyenne du groupe, s son effectif et c un centre quelconque. Développons chaque carré autour de m.

$$\sum_i(x_i-c)^2=\sum_i(x_i-m)^2+s(m-c)^2$$

Les termes croisés disparaissent car la somme des écarts à la moyenne est nulle. Le dernier terme est positif ou nul et s’annule pour c égal à m. Chacune des deux étapes peut donc diminuer le coût ou le laisser inchangé. Cela explique pourquoi le premier essai reste bloqué.

## Prouver que le second résultat est optimal

Sur une droite, attribuer chaque délai au centre le plus proche revient à couper la liste triée au milieu des centres. On peut donc chercher un optimum parmi les cinq coupures. Pour chaque coupure, plaçons les centres aux moyennes.

Après 1, 2, 6, 7 et 13, les coûts respectifs valent 101,2, puis 50,5, puis environ 42,67, puis 26,5 et enfin 90,8. Le minimum est bien atteint après 7.

> Pour ces six délais, on a pu tout vérifier. Avec des données à plusieurs dimensions, plusieurs départs permettent de comparer des solutions. Le meilleur coût observé ne garantit toujours pas le minimum global.
