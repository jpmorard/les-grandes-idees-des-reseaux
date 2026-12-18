# Une droite parfaite à trois heures du matin

La sonde d’un routeur enregistre le trafic pendant la nuit et s’arrête à l’aube. Peut-on prévoir le délai à 18 heures ? Gardons la même route, le même service et des paquets de même taille. Toutes les mesures de ce chapitre sont fictives.

On note x la charge offerte, en dizaines de points de pourcentage de la capacité du lien. Ainsi x = 3 désigne 30 %. Le délai moyen y sur chaque fenêtre se mesure en millisecondes (ms). La nuit, on relève les couples (1, 12), (2, 14), (3, 16) et (4, 18).

![Les points pleins indiquent les mesures de nuit, de 10 à 40 % de charge. Le point creux à 80 % représente une prévision.](regression_droite_heures_creuses_fr.svg)

## Ajuster la droite par les moindres carrés

Dans cette régression linéaire, on prédit y par ax + b. Le résidu est la mesure moins la prévision. On cherche la pente a et la constante b qui rendent minimale la somme des carrés des résidus. Ici, une hausse de dix points de charge ajoute chaque fois 2 ms.

> Délai prévu = 2x + 10. Les quatre résidus sont nuls.

## À vous de prévoir

À 80 % de charge, quel délai la droite prévoit-elle ? La sonde a-t-elle enregistré une charge aussi élevée pendant la nuit ?

**Corrigé.** On obtient 2 × 8 + 10 = 26 ms. La sonde a mesuré des charges de 10 à 40 %. À 80 %, on extrapole. Seule une mesure à cette charge permettrait de vérifier les 26 ms.

[Manuel statistique du NIST · Régression et extrapolation](https://www.itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm)

# Une seule mesure change la pente

Au même instant, le journal du routeur donne 18 ms et le fichier de la sonde indique 38 ms pour x = 4. Refaites le calcul avant de décider quel relevé retenir.

## Retrouver la pente

Pour chaque couple, calculez dx = x moins la moyenne des x et dy = y moins la moyenne des y. La pente vaut la somme des produits dx × dy divisée par la somme des dx². La droite passe par le point moyen. On obtient b en retirant de la moyenne des y le produit de a par la moyenne des x.

![Les trois premiers points sont inchangés. À 40 % de charge, un écart de 20 ms fait pivoter la droite.](regression_mesure_influente_fr.svg)

Avec 38 ms, les moyennes valent 2,5 et 20. Les produits donnent 12 + 3 - 2 + 27 = 40. Les carrés des écarts en x donnent 5. Donc a = 40 / 5 = 8 et b = 20 - 8 × 2,5 = 0. Aux deux extrémités, la même faute de saisie modifie davantage la pente qu’au milieu. C’est l’effet de levier.

## Faut-il corriger le fichier ?

Prévoyez le délai à 80 %. Puis proposez deux explications à l’écart entre les relevés.

**Corrigé.** La droite donne 64 ms, soit 38 ms de plus qu’avant. Vérifiez les paquets retenus, les horloges et les unités. Corrigez une erreur de saisie prouvée. Si une retransmission explique les 38 ms, gardez la mesure et étudiez ce régime à part.

Une sonde muette laisse une donnée manquante. Inscrire zéro créerait un délai fictif.

# Un excellent score pour quelle population ?

Le journal confirme une erreur de saisie. Revenons aux quatre délais initiaux. Pour juger la droite sur un lot, comparons la somme des carrés des résidus S à la somme T des carrés des écarts des délais à leur moyenne sur ce même lot.

> Coefficient de détermination R² = 1 - S / T, si T est positif.

La nuit, S = 0 et T = 20. On obtient R² = 1. Le lendemain, quatre fenêtres réservées au test couvrent les charges 20, 40, 60 et 80 %. Les délais sont 14, 18, 34 et 50 ms.

![À 80 % de charge, le délai mesuré atteint 50 ms. La prévision nocturne vaut 26 ms.](regression_previsions_en_pointe_fr.svg)

## Tester la droite sans la réajuster

Calculez l’erreur absolue moyenne sur le test. La moyenne des délais vaut 29 ms et T vaut 812 ms². Quel est le nouveau R² ?

**Corrigé.** Les prévisions valent 14, 18, 22 et 26 ms. Les écarts absolus sont 0, 0, 12 et 24 ms, soit 9 ms en moyenne. S = 12² + 24² = 720 ms². Sur ce lot, R² = 1 - 720 / 812, soit environ 0,113. Le score peut même devenir négatif si S dépasse T.

## La représentativité de l’échantillon

L’échantillon de nuit décrit les faibles charges. Pour prévoir le délai de toute la journée, il faut aussi couvrir la pointe. Doubler les quatre relevés ne change ni la pente ni ce biais de sélection.

Ici, le délai augmente plus vite au-delà de 40 %. Si la loi restait exactement affine partout et les mesures exactes, la même extrapolation serait juste.

[Manuel statistique du NIST · Examiner les résidus](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm)

# Quelle droite garder pour le service ?

Comparons deux collectes prévues avant le test. La première couvre la nuit. La seconde ajoute, le jour précédent, les charges 50, 60, 70 et 80 % avec des délais de 26, 34, 42 et 50 ms. Les mesures se répètent ici à charge égale pour isoler l’effet de la collecte.

Avec les huit couples, la pente vaut 39 / 7 et la constante 10 / 7. Le R² d’apprentissage descend à 0,933. Sur les quatre fenêtres du lendemain, l’erreur absolue moyenne tombe pourtant de 9 à 3 ms. À 80 %, la nouvelle droite donne (39 × 8 + 10) / 7 = 46 ms, à 4 ms du délai observé.

![Sur le même test, la droite élargie perd en heures creuses et gagne en pointe.](regression_erreurs_par_regime_fr.svg)

## Choisir l’unité qui compte

Chaque fenêtre du test contient autant de requêtes que les autres. Pour ce calcul, toutes les requêtes d’une même fenêtre ont le même délai. En exploitation, 40 % des requêtes arrivent en pointe. Supposons les deux charges de chaque régime équiprobables. Quelle erreur attendre pour la droite de nuit ?

**Corrigé.** En heures creuses, l’erreur moyenne vaut 0 ms. En pointe, elle vaut (12 + 24) / 2 = 18 ms. La moyenne par requête vaut 0,60 × 0 + 0,40 × 18 = 7,2 ms. La pondération modifie le bilan, la droite reste inchangée. Sans mesures de pointe, on ne pourrait pas estimer ces 18 ms par pondération.

## À vérifier sur le terrain

Sur le terrain, deux erreurs opposées peuvent s’annuler dans la moyenne d’une fenêtre. Mesurez aussi les écarts par requête. Réservez des journées entières et comparez les erreurs par site et par charge. Si les délais de pointe sont décisifs, fixez leur tolérance avant l’essai. Toute règle choisie après lecture du test demande de nouvelles données pour être évaluée.
