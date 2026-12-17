# Arrêter l’image avant de connaître la réponse

Une animation permet de suivre un changement. Comment savoir si l’on peut aussi l’expliquer ? Essayez trois gestes. Faites une prévision, observez ce qui varie, puis justifiez le résultat sans rejouer la séquence.

## 1   Avant le premier tirage

On lance deux dés équilibrés et indépendants, l’un clair et l’autre foncé. Quelle somme apparaît le plus souvent à long terme, 7 ou 8 ? Un lecteur pense que les onze sommes possibles ont toutes la même probabilité. Comment le convaincre ?

![Un tableau de six lignes et six colonnes repère les couples dont la somme vaut 7 ou 8. La ligne désigne le premier dé et la colonne le second.](sommes_de_deux_des_denombrement_et_frequences_fr.svg)

Comparez les deux fréquences après 12, 120 et 12 000 lancers dans le notebook. Refaites l’expérience avec une autre graine. Si 8 est en tête après douze lancers, faut-il changer de réponse ?

## 2   Quatre animations à mettre sur pause

Ouvrez les fichiers GIF joints au PDF ou utilisez le notebook pour avancer étape par étape. Masquez la dernière image et écrivez ce que vous prévoyez.

Page 176. Les anneaux montent dans une troisième dimension. Pourquoi le plan qui les sépare à mi-hauteur ne redescend-il pas sur un cercle de rayon 2 ?

Page 239. Les centres des deux essais se déplacent. Quelle frontière s’arrêtera entre 2 et 6 ? Que faudra-t-il calculer pour juger ce résultat ?

Page 241. Un axe tourne devant un nuage de points. Quand les projections s’étalent le plus, quelle variation risque de devenir invisible ?

Page 259. La sonde de nuit gagne en précision. De combien sa moyenne reste-t-elle décalée ?

> Transformez une prévision en une égalité vérifiable sur papier.

# Du mouvement à la preuve

## Six chemins contre cinq

Le tableau contient 36 couples de même probabilité. Pour faire 7, le premier dé peut prendre chacune des six valeurs. Le second est imposé. Pour faire 8, il manque une possibilité car si le premier vaut 1, le second devrait valoir 7.

$$P(S=7)=\frac{6}{36}\qquad P(S=8)=\frac{5}{36}$$

Les fréquences fluctuent, surtout sur douze lancers. La loi des grands nombres justifie leur rapprochement des probabilités à long terme pour des lancers indépendants de même loi. Une simulation finie peut donner l’ordre inverse. Le dénombrement établit les deux valeurs exactes.

## Revenir de l’image au calcul

Pour les anneaux, la hauteur est le carré du rayon. Le plan médian est à la hauteur 5, entre 1 et 9. Dans le plan de départ, le cercle frontière a donc pour rayon la racine de 5, environ 2,24. À mi-chemin de l’animation, la hauteur n’est encore qu’une fraction du carré du rayon.

Pour les délais, les centres du premier essai finissent à 1,5 et 10. Leur milieu vaut 5,75. La répartition devient stable, mais le coût reste de 50,5 contre 26,5 dans le second essai.

Pour les deux capteurs de la page 38, la direction commune porte 90 % de la variance. Quand un capteur gagne une unité et que l’autre en perd une, le point se déplace perpendiculairement à cet axe. Sa projection ne bouge pas.

$$\frac{(1,1)}{\sqrt{2}}\cdot(1,-1)=0$$

Pour la sonde de nuit, la moyenne tend vers 10 ms au lieu de 16. Le biais reste de -6 ms. Dans l’atelier HTML joint au PDF, choisissez « Les plus rapides ». Même pondérée, la moyenne tombe à 12,8 ms. Expliquez quels délais le filtre a écartés.

## Une question de transfert

Remplacez les rayons 1 et 3 par 2 et 4. Le milieu des hauteurs 4 et 16 vaut 10. La frontière a donc pour rayon la racine de 10. On retrouve le raisonnement avec d’autres données, sans revoir le mouvement.

Le rapprochement de la simulation et du dénombrement s’inspire du travail de Jannick Trunkenwald. Le passage entre figure et écriture algébrique fait écho à la thèse de Marc Lalaude-Labayle. Les activités et animations sont originales.

> Un dessin suggère une réponse. Le calcul indique à quelles conditions on peut la garder.
