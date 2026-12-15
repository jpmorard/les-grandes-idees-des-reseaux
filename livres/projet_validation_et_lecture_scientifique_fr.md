# Du calcul guidé au raisonnement autonome
Essayez les pages 153 à 156 sur papier. Pour chaque réponse, écrivez le calcul, une phrase qui en donne le sens et une condition qui pourrait changer la conclusion. Corrigés page 157.
## 1   Retrouver la direction et le facteur
Reprenez la covariance de la page 39. La matrice C a pour première ligne (2,5 et 2) et pour seconde ligne (2 et 2,5). Multipliez-la par u = (1, 1) puis par v = (1, -1), écrits en colonnes. Quel facteur multiplie chaque vecteur ? Expliquez pourquoi deux vecteurs de longueurs différentes peuvent représenter la même direction.
## 2   Distinguer une erreur moyenne d'une perte
Deux prédictions de délai s'écartent des mesures de -3 et +3 millisecondes. Calculez la moyenne des erreurs signées, celle de leurs valeurs absolues et celle de leurs carrés. Donnez les unités. Laquelle de ces trois moyennes peut valoir zéro alors que chaque prédiction est fausse ?
## 3   Interroger la limite de Bayes
Page 73, il y a 18 congestions sur 900 minutes à faible charge et 40 sur 100 à forte charge. Une fausse alerte coûte un point. Une congestion manquée en coûte quatre. Faut-il encore garder le silence dans les deux groupes ? Comparez les coûts moyens et précisez ce que mesure le chiffre de 5,8 %.
## 4   Expliquer un résultat à un collègue
Reprenez les 32,63 points de la page 72. Qu'est-ce qui est maintenu constant ? Qu'est-ce qui change ? Distinguez une comparaison de deux populations d'une comparaison de deux modèles sur la même population.
Corrigé des quatre raisonnements · p. 157

# Pourquoi le meilleur ajustement peut perdre
Un capteur mesure un signal constant mais bruité. On lit 1 pour x = -1, 3 pour x = 0 et 1 pour x = 1. Sur une deuxième série indépendante aux mêmes positions, les trois valeurs observées valent 1.
## Deux fonctions candidates
La première prédit partout la moyenne des trois mesures d'entraînement. La seconde prédit 3 - 2x². Faites un tableau des six erreurs. Laquelle gagne sur les trois premières mesures ? Laquelle gagne sur les trois suivantes ? Utilisez la moyenne des carrés, sans pénalité.
![Figure du projet](surapprentissage_capteur_fr.svg)
## Le rôle de la régularisation
Pour relier cette expérience à la page 44, posez f(x) = a + bx². Ajoutez au coût moyen d'entraînement le terme lambda × b². L'ordonnée a reste libre. Plus lambda est grand, plus un grand coefficient de courbure coûte cher. Pour les deux candidats fixés, trouvez la valeur de lambda qui les met à égalité.
## Une troisième possibilité
Peut-on aussi ajuster a et b à nouveau pour chaque lambda ? Expliquez sur quelles données choisir lambda et sur quelles données mesurer ensuite la performance. Si vous avez consulté la deuxième série pour choisir, quel rôle peut-elle encore jouer ?
Vérifier les calculs et la dérivation · p. 158

# Un projet avec des mesures réelles
Vous devez prévoir les douze moyennes mensuelles de dioxyde de carbone au Mauna Loa, à Hawaï, en une seule fois à la fin de l'année précédente. La fraction molaire dans l'air sec est exprimée en parties par million (ppm). L'exercice utilise un extrait rétrospectif des données de la NOAA, l'agence américaine d'observation de l'océan et de l'atmosphère.
## Contrôler avant de calculer
Le fichier co2_mensuel_mauna_loa_2016_2021.csv contient 72 lignes de données. Pour travailler dans un tableur, importez seulement les 60 premières observations avant de fixer votre choix. Le point marque les décimales. Vérifiez la suite des mois, les doublons, les valeurs manquantes et la colonne jours. Elle compte les jours ayant contribué à la moyenne. Un mois incomplet exige un examen de la couverture. Évitez de remplacer une mesure absente par zéro.
![Figure du projet](validation_temporelle_co2_fr.svg)
## S'engager sur une règle de comparaison
A reprend la valeur du même mois un an plus tôt. B y ajoute la moyenne de tous les écarts à douze mois disponibles dans le passé. C ajoute seulement la moyenne des douze derniers écarts à douze mois. Calculez chaque écart en soustrayant la valeur ancienne de la plus récente.
Pour 2019, utilisez les données de 2016 à 2018. Pour 2020, ajoutez 2019 à l'entraînement. Classez les règles sur les 24 erreurs absolues de validation. Décidez du critère avant de lire les résultats. Gardez 2021 à part.
## Un contrôle qui peut échouer
Dans une copie de travail, retirez un mois de 2018. Avant de relancer le calcul, expliquez pourquoi la ligne située douze positions plus haut peut alors correspondre au mauvais mois. Vérifiez que le script signale une anomalie. Reprenez ensuite le fichier intact.
[NOAA Global Monitoring Laboratory · moyennes mensuelles du Mauna Loa](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt)

# Votre rapport avant de voir le corrigé
Votre destinataire doit choisir une règle de prévision. Rédigez une page comportant un tableau chiffré, une recommandation conditionnelle et une limite. Gardez une copie datée de votre prédiction avant de découvrir les résultats de 2021.
## Une première prévision à la main
Pour janvier 2019, la référence A reprend 408,15 ppm. La moyenne des 24 écarts annuels disponibles fin 2018 vaut environ 2,15125 ppm. Quelle est la prévision B ? La mesure de janvier 2019 vaut 411,03 ppm. Comparez les deux erreurs absolues.
## Deux exécutions distinctes
Enregistrez le fichier CSV et le script joint dans un même dossier. Avec Python 3.9 ou ultérieur, lancez la première commande depuis ce dossier. Recopiez les scores de validation et justifiez votre choix. Le script sélectionne la règle qui minimise le critère annoncé.
> python3 validation_temporelle_mauna_loa_fr.py
Ensuite seulement, ouvrez le test. La règle retenue est réajustée sur toutes les données disponibles jusqu'en décembre 2020. Elle reste fixe pendant les douze mois suivants.
> python3 validation_temporelle_mauna_loa_fr.py --test
## Deux objections à traiter
Que se passerait-il si les mois étaient mélangés au hasard ? Que peut-on affirmer après un seul test annuel ? Indiquez ce que vous contrôleriez sur un autre site.
## Lecture critique indépendante
Dans la figure 1 de Guo et ses coauteurs, quel réseau classe le mieux ? Lequel paraît le mieux calibré ? Expliquez pourquoi les panneaux du bas seuls ne suffisent pas à recalculer l'erreur de calibration de la page 151.
[Ouvrir l'article de Guo et ses coauteurs · figure 1](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf)

# Corrigé des quatre raisonnements
## 1   La direction appartient au vecteur
Cu = (2,5 + 2, 2 + 2,5) = (4,5 et 4,5), soit 4,5u. Pour v, la première ligne donne 2,5 - 2 = 0,5 et la seconde 2 - 2,5 = -0,5. Ainsi Cv = 0,5v. Les nombres 4,5 et 0,5 sont les valeurs propres. Les vecteurs u et v indiquent les directions correspondantes.
Si on double u, la linéarité donne C(2u) = 2Cu = 4,5 × (2u). La longueur change, la direction et la valeur propre restent les mêmes. En analyse en composantes principales, on ramène les vecteurs à la longueur 1 pour comparer les variances projetées.
## 2   Trois questions sur les mêmes écarts
Le biais empirique vaut (-3 + 3) / 2 = 0 ms. L'erreur absolue moyenne vaut (3 + 3) / 2 = 3 ms. L'erreur quadratique moyenne vaut (9 + 9) / 2 = 9 ms². Sa racine vaut 3 ms. Seule la moyenne signée autorise la compensation de deux écarts opposés.
## 3   Changer le coût change la décision
À faible charge, le silence coûte 4 × 18 = 72 points et l'alerte 882. À forte charge, le silence coûte 160 points et l'alerte 60. Alertez donc à forte charge seulement. Le coût moyen tombe de 232 / 1 000 à 132 / 1 000, soit 0,132 point par minute.
Cette règle fait 18 + 60 = 78 erreurs. Elle dépasse les 58 erreurs de la page 73 mais coûte moins cher. Le risque de 5,8 % était optimal pour des erreurs de même coût et pour la seule information disponible.
## 4   Fixer la comparaison
À architecture fixée, le réseau passe de 66,33 % à 98,96 % quand la géométrie change. Sur le seul cas de type XOR, remplacer la régression logistique par le réseau donne 98,96 - 63,29 = 35,67 points. Les deux écarts répondent à des questions différentes. À corrélations identiques, les probabilités conditionnelles peuvent changer. Le score du réseau ne donne donc pas, à lui seul, le risque optimal de Bayes.
Reprendre les quatre questions · p. 153

# Corrigé du choix de modèle
## Les classements s'inversent
La constante vaut 5/3. Sur l'entraînement, ses erreurs valent 2/3, -4/3 et 2/3. La moyenne des carrés vaut (4 + 16 + 4) / 27 = 8/9. Sur la deuxième série, chaque erreur vaut 2/3 et la moyenne des carrés vaut 4/9.
La parabole passe par les trois premières mesures. Sa perte d'entraînement vaut zéro. Sur la deuxième série, ses erreurs valent 0, 2 et 0. La perte vaut 4/3. Elle a appris le pic isolé du milieu. Voici un exemple de surapprentissage.
## Pénaliser deux candidats déjà fixés
Le coefficient b de la constante est nul. Son coût reste 8/9. Pour la parabole, b = -2 et le coût pénalisé vaut 4 × lambda. L'égalité survient pour lambda = 2/9. Ce seuil ne vaut que pour les deux fonctions proposées. La pénalité peut réduire la sensibilité au bruit au prix d'un biais si la courbure est réelle.
## Si l'on réajuste tous les coefficients
Pour un coefficient b fixé, minimiser la moyenne des carrés impose une erreur signée moyenne nulle. Résolvez 2(a + b - 1) + (a - 3) = 0. Vous obtenez a = (5 - 2b) / 3. En remplaçant a, il reste une seule inconnue.
> J(b) = 2(b + 2)² / 9 + lambda × b²
Sa dérivée vaut 4(b + 2) / 9 + 2 × lambda × b. Pour lambda positif ou nul, la courbe est convexe et son minimum est atteint en b = -4 / (2 + 9 × lambda). Avec lambda = 2/9, on a b = -1 et a = 7/3. Cette fonction intermédiaire diffère des deux candidates.
## Ce que l'on peut conclure
La validation sert à choisir la pénalité. Si vous avez choisi sur la deuxième série, il faut une troisième série indépendante pour tester ce choix. Répéter les tirages permettrait d'étudier la sensibilité de la courbe au bruit.
Retour aux observations du capteur · p. 154

# Corrigé du projet de prévision
## Du premier mois aux deux validations
En janvier 2019, B prévoit 408,15 + 2,15125 = 410,30125 ppm. Son erreur absolue vaut 0,72875 ppm, contre 2,88 ppm pour A. Un seul mois ne tranche pas la comparaison. Le graphique résume les douze erreurs absolues de chaque année par leur moyenne.
![Figure du projet](scores_validation_mauna_loa_fr.svg)
Pour 2019, B estime une hausse sur 24 écarts et C sur 12. Pour 2020, B en utilise 36 et C toujours 12. Supprimer un mois décale les correspondances annuelles. Le script compare chaque date à la date attendue et refuse la série trouée. Les deux périodes intactes ont la même longueur. La moyenne de leurs deux scores donne donc le même poids à chacun des 24 mois.
## Un choix arrêté avant le test
Sur les deux validations, A obtient 2,749 ppm, B obtient 0,484 ppm et C obtient 0,674 ppm, après arrondi des résultats finaux. B gagne sur chacune des deux années. Ce découpage est une validation croisée temporelle à fenêtre d'entraînement croissante.
## Un an de test
Fin 2020, B utilise 48 écarts et ajoute 2,45021 ppm environ au même mois de 2020. Pour janvier, 413,59 + 2,45021 donne 416,04021 ppm. La mesure vaut 415,49 ppm. Sur les douze mois de 2021, l'erreur absolue moyenne vaut 0,346 ppm contre 2,201 ppm pour A.
Mélanger les dates pourrait placer dans l'entraînement des observations postérieures à la décision. Les résultats décrivent une reconstitution avec les données archivées. Ils ne tiennent pas compte des délais de publication ni des révisions historiques.
Retrouver les données et le protocole · p. 155

# Défendre une conclusion scientifique
## Lire la figure avant de citer le score
Dans la figure 1 de Guo et ses coauteurs, sur le jeu d'images CIFAR-100, le taux d'erreur de classification passe de 44,9 % pour LeNet à 30,6 % pour ResNet. Le second réseau gagne 14,3 points de réussite. Pourtant, le premier suit mieux la diagonale de calibration.
Les diagrammes du bas comparent confiance et réussite par intervalle. Pour pondérer les écarts, il manque la part des observations de chaque intervalle. Les histogrammes du haut la renseignent. Pour un calcul exact, demandez les effectifs et les valeurs non arrondies. Une figure imprimée donne surtout un ordre de grandeur.
## Décider ce que le test autorise
Pour le Mauna Loa en 2021, retenez la règle B face à A selon le critère annoncé. Les douze erreurs d'une même année peuvent être dépendantes. Une année favorable fournit peu d'information sur les ruptures de tendance. Sur un autre site, vérifiez les unités, la couverture et le cycle saisonnier avant de refaire la comparaison chronologique.
## Barème du rapport sur dix
Accordez deux points par ligne si la preuve figure dans le rapport, un si elle est partielle et zéro si elle manque. Cette grille est indépendante des deux bilans précédents.
- Données. Citez la source et rendez compte du contrôle des 72 mois.
- Protocole. Précisez les dates de décision et la référence A.
- Calcul. Reconstituez un mois et le classement de validation sans consulter le test.
- Interprétation. Donnez le résultat de 2021 et une limite de généralisation.
- Lecture. Distinguez classement et calibration en identifiant les poids manquants.
## À reprendre une semaine plus tard
Imaginez que manquer un pic de débit coûte quatre fois plus cher qu'une surestimation de même taille. Écrivez le nouveau critère avant de refaire le découpage. Expliquez pourquoi le classement précédent ne suffit plus.
Reprendre le rapport sans le corrigé · p. 156
