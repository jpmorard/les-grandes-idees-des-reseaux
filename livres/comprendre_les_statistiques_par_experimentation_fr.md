# Comprendre les statistiques par l’expérimentation

[Expériences avec Python 3.9 ou ultérieur](comprendre_les_statistiques_par_experimentation_fr.py). Dans le dossier livres, exécutez `python3 comprendre_les_statistiques_par_experimentation_fr.py`. Les simulations sont fictives. Le quartet reprend les données de F. J. Anscombe (1973).

## 1. Deux réseaux de même délai moyen

Sur le réseau A, dix requêtes prennent chacune 15 millisecondes (ms). Sur B, cinq prennent 5 ms et cinq prennent 25 ms. Si le service promet une réponse en moins de 20 ms, peut-on choisir entre ces réseaux à partir de leur seule moyenne ?

### Lire un histogramme

Regroupons les délais par intervalles de 10 ms. La barre qui commence à 10 compte les délais supérieurs ou égaux à 10 et strictement inférieurs à 20. Toutes les classes ont ici la même largeur. La hauteur indique le nombre de requêtes.

**Effectifs sur dix requêtes · même échelle de 0 à 10**

### Même centre, deux formes

Sur A, le total vaut 10 × 15 = 150 ms. Sur B, il vaut 5 × 5 + 5 × 25 = 150 ms. La division par dix donne 15 ms dans les deux cas. Pourtant B présente deux groupes et aucune de ses requêtes ne dure 15 ms.

### Exercice · Changez la largeur des classes

Combien de requêtes respectent la promesse ? Redessinez les histogrammes avec une seule classe allant de 0 à 30 ms, borne supérieure exclue. Que perd-on ?

Corrigé. Dix requêtes sur dix arrivent à temps sur A, cinq sur dix sur B. La classe unique contient dix requêtes dans les deux cas. Elle efface la différence que l’on cherchait à mesurer. Gardez une borne à 20 ms pour lire directement les dépassements ou les égalités au seuil.

Python · Depuis le dossier livres, lancez le fichier ci-dessous pour les douze expériences.

### À vérifier avec Python

Regroupez ensuite les mesures par classes de 20 ms. Vérifiez que l’on peut toujours compter les requêtes arrivées avant l’échéance.

Python · `histogramme([5]*5 + [25]*5)`

[Mike X Cohen · Statistics_book · chapitre 3](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch03_visualization.ipynb)

## 2. Faut-il écarter un délai de 100 ms ?

Une sonde rapporte neuf délais de 10 ms et un de 100 ms. Ce dernier point attire le regard. C’est peut-être une erreur de mesure. C’est peut-être aussi la seule trace d’une retransmission qui a fait attendre un utilisateur.

### Deux résumés, deux réactions

La moyenne utilise chaque valeur. La médiane dépend de la position des valeurs après tri. Pour dix observations, on prend la moyenne des cinquième et sixième délais. Dans les deux séries ci-dessous, ils valent 10 ms.

**Un point par requête · les points superposés sont empilés**

### Remplacer une observation

Si les dix délais valaient 10 ms, le total serait de 100 ms. Remplacer un seul 10 par 100 ajoute 90 ms. La moyenne augmente donc de 90 / 10 = 9 ms. Elle passe à 19 ms, tandis que la médiane reste à 10 ms.

### Exercice · L’alarme doit-elle disparaître ?

Le service déclenche une alarme au-delà de 50 ms. Calculez la proportion de dépassements avant et après suppression du point. Quelle vérification mener avant de publier le résultat ?

Corrigé. Avec le point, 1 / 10 = 10 % des requêtes dépassent le seuil. Sans lui, 0 / 9 = 0 %. Vérifiez l’unité, l’horodatage et les éventuelles retransmissions. Si le délai est réel, conservez-le dans le bilan du service. Si le capteur a réellement dysfonctionné, documentez la correction.

Une mesure atypique mérite une enquête. Sa rareté seule ne permet pas de trancher.

### À vérifier avec Python

Remplacez 100 par 1 000 ms. La médiane reste à 10 ms. La moyenne atteint maintenant 109 ms.

Python · `resume([10]*9 + [100])`

[Mike X Cohen · Statistics_book · chapitre 7](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch07_dataQC.ipynb)

## 3. La fréquence finit-elle par se stabiliser ?

Un simulateur perd chaque paquet indépendamment avec une probabilité de 10 %. Après dix paquets, trois ont été perdus. Est-ce une raison de croire que le simulateur est mal réglé ?

### La loi des grands nombres

Codez chaque perte par 1 et chaque succès par 0. La moyenne de ces indicateurs est la fréquence des pertes. Pour ces essais indépendants de même loi, la probabilité de s’écarter de plus d’une tolérance fixée de la vraie proportion tend vers zéro quand la taille augmente.

**Fréquence cumulée des pertes · un seul tirage, quatre étapes**

### Pourquoi le résultat devient plus précis

Chaque indicateur a une variance de 0,1 × 0,9 = 0,09. Les variances des n indicateurs indépendants s’additionnent. Diviser leur somme par n divise sa variance par n². L’écart-type de la fréquence vaut donc 0,3 / √n. Il passe de 3 points pour 100 paquets à 0,3 point pour 10 000.

### Exercice · Le prochain paquet

Après 100 paquets, on a observé 13 pertes. Quelle fréquence obtiendra-t-on si le paquet suivant se perd ? Quelle est la probabilité de cette perte dans notre modèle ?

Corrigé. La fréquence monte à 14 / 101, soit 13,86 %. Elle vient de s’éloigner de 10 %. La probabilité du prochain échec reste de 10 %. Les tirages indépendants ne compensent pas les écarts passés.

Changez la graine du simulateur. La trajectoire varie. Un biais de collecte persistant, comme celui de la page 42, demande une autre correction.

### À vérifier avec Python

La ligne orange marque 10 %. Avec la graine 83, les quatre fréquences valent 30 %, 13 %, 9,6 % et 10,13 %.

Python · `frequences(10000, graine=83)[-1]`

[Mike X Cohen · Statistics_book · chapitre 9](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch09_sampling.ipynb)

## 4. Pourquoi la courbe en cloche apparaît-elle ?

Une requête prend 10 ms dans trois cas sur quatre et 30 ms dans le dernier cas. Un délai individuel n’a donc que deux valeurs possibles. Que devient la forme de la distribution si l’on recommence de nombreuses fois une mesure de n requêtes indépendantes ?

### Centrer, puis changer d’échelle

Le délai moyen théorique vaut 0,75 × 10 + 0,25 × 30 = 15 ms. La variance des délais vaut 0,75 × 5² + 0,25 × 15² = 75 ms². Pour comparer des lots de tailles différentes, on soustrait 15 à chaque moyenne de lot, puis on divise par son erreur standard √(75 / n).

**Moyennes centrées réduites · probabilités entre −4 et +4**

### Le théorème central limite

Pour des observations indépendantes de même loi et de variance finie non nulle, la moyenne ainsi transformée tend en loi vers la loi normale centrée réduite. Les barres donnent ici les probabilités binomiales exactes. La forme s’arrondit même si les délais individuels restent à 10 et 30 ms.

### Exercice · Retrouver la barre centrale

Dans un lot de quatre requêtes, combien de délais de 30 ms donnent une moyenne de 15 ms ? Quelle est la probabilité correspondante ?

Corrigé. Un seul délai long suffit. Il peut occuper quatre places. La probabilité vaut 4 × 0,25 × 0,75³ = 0,421875. La barre centrale représente ainsi environ 42,2 % des lots de quatre.

La page 51 décrit le resserrement des moyennes. Ici, on étudie leur forme après avoir compensé ce resserrement.

### À vérifier avec Python

Entre −1 et +1, la masse passe de 42,2 % à 68,8 % entre les deux figures. Une loi normale centrée réduite y place environ 68,3 % de sa masse.

Python · `moyenne_standardisee(64)`

[Mike X Cohen · Statistics_book · chapitre 9](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch09_sampling.ipynb)

## 5. Que signifie une valeur p ?

On compare deux routes A et B sur dix essais indépendants, sans égalité. Avant la collecte, on décide de chercher uniquement si B est plus souvent rapide que A. B gagne neuf fois. Pourrait-on obtenir un résultat aussi favorable si les deux routes avaient les mêmes chances ?

### Construire le modèle de référence

Sous l’hypothèse nulle, la probabilité d’une victoire de B est de 1/2 à chaque essai. Chaque essai double le nombre de suites possibles. Après dix essais, on obtient 1 024 suites équiprobables. On peut les regrouper selon le nombre de victoires.

**Nombre de suites possibles · en orange, 9 ou 10 victoires**

### Compter les résultats au moins aussi favorables

Il existe dix façons de placer l’unique défaite de B et une seule façon de gagner les dix essais. Pour ce test unilatéral, la valeur p vaut donc (10 + 1) / 1 024, soit environ 1,07 %. Le calcul suppose l’hypothèse nulle vraie. Il ne donne pas la probabilité que cette hypothèse soit vraie.

### Exercice · Si B gagnait huit fois

Combien de suites comportent exactement deux défaites ? Au seuil de 5 % fixé à l’avance, huit victoires suffiraient-elles à rejeter l’égalité des chances ?

Corrigé. On choisit deux positions distinctes parmi dix, soit 10 × 9 / 2 = 45 possibilités. La queue de distribution contient alors 45 + 10 + 1 = 56 suites. La valeur p vaut 5,47 %. On ne rejette pas l’égalité, sans pour autant avoir démontré que les routes se valent.

Compter les victoires ne dit rien du temps gagné. Mesurez aussi les écarts de délai en millisecondes.

### À vérifier avec Python

Si les deux directions avaient été retenues avant la collecte, il faudrait aussi compter zéro ou une victoire. La valeur p bilatérale serait alors de 22 / 1 024.

Python · `queue(10, 9), queue(10, 8)`

[Mike X Cohen · Statistics_book · chapitre 10](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch10_hypotheses.ipynb)

## 6. Le quartet d’Anscombe

Peut-on retrouver un nuage de points à partir de sa moyenne, de sa corrélation et de sa droite de régression ? Francis Anscombe a proposé quatre jeux de onze couples pour mettre cette intuition à l’épreuve. Observez les points avant de lire les chiffres.

### Quatre ajustements presque identiques

Les quatre graphiques ont les mêmes axes. La droite représente la valeur ajustée de y pour un x donné. Sa pente mesure la variation de cette valeur lorsque x augmente d’une unité.

**Abscisse x de 0 à 20 · ordonnée y de 0 à 15**

### Du calcul au diagnostic

Dans chaque série, la moyenne de x vaut 9 et celle de y vaut environ 7,50. La corrélation est voisine de 0,816. La pente vaut environ 0,50. La droite passe par le point moyen, donc sa constante vaut environ 7,50 − 0,50 × 9 = 3.

### Exercice · Cacher un seul point

Quelle série suggère une courbe ? Dans laquelle une observation s’écarte nettement d’un alignement ? Masquez le point le plus à droite du quatrième dessin. Peut-on encore estimer une pente ?

Corrigé. La série II dessine une courbe. Dans III, un point se détache de la droite formée par les autres. Dans IV, les dix points restants ont tous x = 8. La variance de x est alors nulle. Aucune variation de x ne permet d’estimer une pente.

Pour relier charge et délai, vérifiez combien de charges distinctes ont réellement été essayées. Voir aussi les pages 41 et 79.

### À vérifier avec Python

Pour la série IV, les deux derniers nombres renvoyés sont la pente et la constante. Retirez le point (x = 19, y = 12,50) pour constater la perte de la pente.

Python · `ajustement(*quartet()[3])`

[Mike X Cohen · Statistics_book · chapitre 12](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch12_correlation.ipynb)

[Données du quartet](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/anscombe.html)

## 7. Le bootstrap, ou l’art de tirer avec remise

Quatre requêtes indépendantes ont pris 10, 10, 10 et 30 ms. Leur moyenne vaut 15 ms. Pour imaginer comment elle varierait si l’on recommençait la collecte, utilisons ces quatre observations comme une petite population provisoire.

### Reconstituer un échantillon de même taille

Inscrivez chaque observation sur une carte. Tirez une carte au hasard, notez son délai et remettez-la dans le paquet. Répétez ce geste quatre fois, puis calculez la moyenne. Il existe 4 × 4 × 4 × 4 = 256 suites de cartes équiprobables, que le programme énumère toutes.

**Nombre de tirages pour chaque moyenne en millisecondes**

### D’où vient la dispersion ?

Chaque apparition de la carte 30 ajoute 20 / 4 = 5 ms à la moyenne de base de 10 ms. Selon qu’elle sort zéro, une, deux, trois ou quatre fois, la moyenne vaut 10, 15, 20, 25 ou 30 ms. L’écart-type de ces moyennes, environ 4,33 ms, estime ici l’erreur standard de la moyenne.

### Exercice · Retrouver la première barre

Combien de suites ne contiennent jamais la carte 30 ? Si l’on tirait les quatre cartes sans remise, combien de moyennes distinctes obtiendrait-on ?

Corrigé. Avec remise, trois cartes conviennent à chacune des quatre positions, soit 3 × 3 × 3 × 3 = 81 suites. Sans remise, on finirait toujours avec les quatre cartes. Toutes les moyennes vaudraient 15 ms.

Quatre mesures illustrent le mécanisme. Elles ne suffisent pas à caractériser les délais rares. En présence de dépendance temporelle, il faut aussi repenser l’unité de tirage.

### À vérifier avec Python

La barre à 15 ms correspond à une seule carte de 30 ms. Il y a quatre positions possibles et trois choix à chacune des trois autres places, soit 4 × 27 = 108.

Python · `bootstrap([10, 10, 10, 30])`

[Mike X Cohen · Statistics_book · chapitre 13](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch13_confidenceIntervals.ipynb)

## 8. Tester en permutant les étiquettes

Six essais indépendants ont été répartis au hasard, trois par configuration. A donne 10, 11 et 12 ms. B donne 16, 17 et 18 ms. La différence des moyennes B moins A vaut 17 − 11 = 6 ms. Aurait-on pu observer un tel écart par la seule répartition des essais ?

### Rejouer le tirage au sort

Supposons que changer de configuration ne modifie aucun délai individuel. Les six valeurs restent alors fixes. Chacune des façons de choisir les trois essais attribués à A est aussi probable que les autres. Les trois essais restants vont à B.

**Une pastille par répartition · écart B moins A en ms**

### Garder les deux sens de l’écart

Il existe 6 × 5 × 4 / (3 × 2 × 1) = 20 groupes A possibles. Le plus grand écart s’obtient en attribuant à A les trois délais les plus courts. Échanger A et B donne l’écart opposé. Ces deux cas sont les seuls à atteindre 6 ms en valeur absolue.

### Exercice · Que peut-on conclure à 5 % ?

Calculez la valeur p bilatérale. Avec trois essais par groupe et ce plan de tirage, serait-il possible d’obtenir une valeur strictement inférieure à 5 % en écartant davantage les deux groupes ?

Corrigé. La valeur p est 2 / 20 = 10 %. Même avec une séparation plus grande, chaque répartition extrême conserve sa symétrique. On ne peut donc pas descendre sous 10 % avec ce test exact bilatéral.

Le bootstrap de la page 55 tire des observations avec remise. Ici, chaque observation apparaît une seule fois et seule son affectation change.

### À vérifier avec Python

Avec quatre essais par groupe, on aurait 70 répartitions et une valeur minimale de 2 / 70, soit environ 2,86 %.

Python · `list(permutations([10, 11, 12, 16, 17, 18], 3))`

[Mike X Cohen · Statistics_book · chapitre 16](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch16_permutation.ipynb)

## 9. Combien d’essais pour détecter un gain ?

Reprenons les deux routes de la page 53. Supposons que B gagne réellement trois fois sur quatre. Même dans ce cas, un petit échantillon peut donner trop peu de victoires pour que le test détecte cet avantage.

### Fixer la règle avant les mesures

Pour chaque taille, cherchons le plus petit nombre de victoires dont la probabilité d’être atteint ou dépassé sous l’égalité des chances vaut au plus 5 %. Avec 10 essais, il en faut 9. Avec 20 essais, il en faut 15. Avec 40 essais, il en faut 26.

**Puissance du test unilatéral si B gagne avec probabilité 0,75**

### Changer de probabilité, garder la règle

La puissance est la probabilité de rejeter l’hypothèse nulle pour un effet donné. Avec dix essais indépendants et une chance de victoire de 0,75, on additionne les probabilités de neuf et dix victoires. Le calcul donne 10 × (0,75 puissance 9) × 0,25 + (0,75 puissance 10), soit 24,4 %.

### Exercice · Préparer la campagne de mesures

Vous visez une puissance d’au moins 80 %. Parmi les trois tailles proposées, laquelle convient ? Quelle probabilité reste-t-il de ne pas détecter l’effet supposé ?

Corrigé. Seuls les 40 essais franchissent la cible parmi ces trois choix. La puissance vaut environ 94,6 %. Le risque de manquer l’avantage supposé est donc voisin de 5,4 %. Ce calcul ne dit pas que 40 est la plus petite taille possible.

Recommencez avec une probabilité de victoire de 0,60. Plus l’effet se rapproche de l’égalité, plus il devient difficile à distinguer du hasard.

### À vérifier avec Python

La fonction renvoie le nombre de victoires exigé, le risque de fausse alarme sous l’égalité et la puissance pour la probabilité choisie.

Python · `puissance(40, 0.60)`

[Mike X Cohen · Statistics_book · chapitre 17](https://github.com/jpmorard/Statistics_book/blob/main/python/stats_ch17_power.ipynb)

## 10. Quand vingt tests font sonner l’alarme

Un tableau de bord compare vingt routes à leurs références. On suppose que rien n’a changé, que les tests sont indépendants et que chacun déclenche à tort une alarme avec une probabilité de 5 %. Le risque d’avoir au moins une alarme vaut-il aussi 5 % ?

### Passer par l’événement contraire

Pour une route, la probabilité de ne pas déclencher est 0,95. Pour deux routes indépendantes, elle vaut 0,95 × 0,95. Pour vingt routes, on multiplie vingt fois le même facteur. Il reste environ 35,85 % de chances de n’avoir aucune alarme.

**Probabilité d’au moins une fausse alarme · tests indépendants**

### Protéger l’ensemble des décisions

La probabilité d’au moins une fausse alarme vaut 1 − (0,95 puissance 20), soit 64,15 %. La correction de Bonferroni répartit un risque global de 5 % entre vingt tests. Elle fixe le seuil individuel à 0,05 / 20 = 0,0025, soit 0,25 %.

### Exercice · Une route affiche une valeur p de 0,01

L’alarme se déclencherait-elle pour un seul test prévu au seuil de 5 % ? Et si la route avait été repérée après examen des vingt tests corrigés ?

Corrigé. Pour un seul test, 0,01 est inférieur à 0,05. Pour les vingt tests, 0,01 dépasse 0,0025. La correction limite le risque d’au moins une fausse alarme par la somme des vingt risques, même lorsque les routes partagent des liens et que leurs résultats dépendent les uns des autres.

Le prix de cette prudence est une baisse possible de puissance. Définissez avant la collecte les comparaisons qui guideront réellement la décision.

### À vérifier avec Python

Pour cinq tests, le seuil individuel corrigé serait de 1 %. La décision dépend donc de la famille de comparaisons définie au départ.

Python · `famille(20)`

[Jon Krohn · Machine Learning Foundations · notebook 6](https://github.com/morard/ML-jonkrohn-foundations/blob/master/notebooks/6-statistics.ipynb)

## 11. Combien coûte une mauvaise probabilité ?

Sur un lien, une minute sur quatre est congestionnée en moyenne. Deux modèles annoncent toujours la même probabilité, 25 % pour A et 50 % pour B. Une règle de décision qui exige plus de 50 % ne déclenche jamais. Comment distinguer les deux prévisions ?

### Donner un coût à la surprise

Si le modèle attribue la probabilité q à l’événement qui se réalise, sa perte vaut le logarithme en base 2 de 1/q, exprimé en bits. Un événement annoncé à 1/2 coûte un bit. À 1/4, il coûte deux bits. À 3/4, le logarithme de 4/3 vaut environ 0,415 bit. Pour une minute sans congestion, il faut utiliser la probabilité complémentaire.

**Perte moyenne en bits par minute · fréquence réelle de 25 %**

### Entropie et entropie croisée

Pour A, la perte moyenne vaut environ 0,25 × 2 + 0,75 × 0,415, soit 0,811 bit. C’est l’entropie de cette loi binaire. Pour B, les deux issues coûtent un bit. Cette moyenne calculée avec les probabilités annoncées par B et les fréquences réelles s’appelle l’entropie croisée.

### Exercice · Chiffrer le surcoût

Quelle perte moyenne supplémentaire entraîne la prévision de B ? Si un modèle annonce une congestion avec une probabilité de 1/8 et qu’elle survient, quelle est la perte pour cette minute ?

Corrigé. B coûte environ 1 − 0,811 = 0,189 bit de plus par minute. Cette différence est la divergence de Kullback-Leibler de la loi réelle vers la loi annoncée. Pour 1/8, la perte vaut trois bits car 1/8 = 2 à la puissance −3.

Une décision binaire identique peut masquer une grande différence dans la qualité des probabilités. Ces bits mesurent une perte d’information, pas un débit reçu.

### À vérifier avec Python

Le modèle C du graphique annonce 75 %. Sa perte moyenne atteint 1,604 bit. Il donne une forte probabilité à l’issue la moins fréquente.

Python · `entropie_croisee(0.25, 0.5)`

[Jon Krohn · Machine Learning Foundations · notebook 5](https://github.com/morard/ML-jonkrohn-foundations/blob/master/notebooks/5-probability.ipynb)

## 12. Pourquoi la descente de gradient oscille-t-elle ?

Pour prévoir un délai par une constante b, on dispose de deux observations, 10 et 30 ms. On cherche la valeur qui minimise la moyenne des erreurs au carré. Le calcul direct donne la solution. Utilisons-la pour vérifier une méthode itérative.

### De la dérivée au déplacement

En développant les carrés, on obtient J(b) = ((b − 10)² + (b − 30)²) / 2 = (b − 20)² + 100. La dérivée vaut 2(b − 20). À chaque étape, retranchons à b cette dérivée multipliée par un pas positif. Partons de zéro.

**Prévision en ms · cible à 20 ms, quatre mises à jour**

### Lire la distance à la cible

Notons a le pas. Après la mise à jour, l’écart à 20 vaut (1 − 2a) × (b − 20). Pour a = 0,25, l’écart est divisé par deux. Pour a = 0,5, il devient nul en une étape. Pour a = 1, il change de signe en gardant la même amplitude.

### Exercice · Essayer un pas de 1,1

Calculez les deux premières prévisions. Pourquoi la seconde est-elle négative alors que tous les délais mesurés sont positifs ?

Corrigé. La première prévision vaut 0 − 1,1 × (−40) = 44 ms. La suivante vaut 44 − 1,1 × 48 = −8,8 ms. Le facteur −1,2 amplifie l’écart. La méthode ne contraint pas la prévision à rester positive.

Pour cette fonction, la convergence depuis zéro exige que la valeur absolue de 1 − 2a soit inférieure à 1, donc 0 < a < 1. Une autre échelle de coût change cette plage.

### À vérifier avec Python

Changez le pas en 0,75. La prévision passe alternativement de part et d’autre de 20 ms, mais l’amplitude de l’erreur diminue de moitié à chaque étape.

Python · `descente(1.1)`

[Jon Krohn · Machine Learning Foundations · notebook 8](https://github.com/morard/ML-jonkrohn-foundations/blob/master/notebooks/8-optimization.ipynb)
