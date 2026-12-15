[Expériences Python](science_des_donnees_et_decisions_reseau_fr.py) · Depuis le dossier livres, lancez `python3 science_des_donnees_et_decisions_reseau_fr.py 95` ou omettez la page pour tout exécuter. Python 3.9 ou ultérieur. Toutes les données des exercices sont fictives.

# Les pièges avancés du raisonnement statistique

## Quand le classement s’inverse

Un paquet est compté comme réussi s’il arrive avant l’échéance. À faible charge, A réussit 90 envois sur 100 et B en réussit 800 sur 1 000. À forte charge, A en réussit 600 sur 1 000 et B, 50 sur 100. Quel algorithme choisiriez-vous ?

**Taux de réussite en % · mêmes proportions de charge à droite**

A observé = 62,73 · B observé = 77,27 · A à parts égales = 75 · B à parts égales = 65

### Le paradoxe de Simpson

À faible charge, A mène par 90 % contre 80 %. À forte charge, A mène encore par 60 % contre 50 %. Pourtant A totalise 690 succès sur 1 100 et B en totalise 850 sur 1 100. La plupart des paquets de A ont emprunté le réseau au moment le plus difficile.

Pour comparer les deux règles à trafic identique, attribuons la moitié des paquets à chaque régime. A obtient (90 + 60) / 2 = 75 %. B obtient (80 + 50) / 2 = 65 %. Ce calcul répond à une autre question que le bilan de la journée.

### Exercice

Que donnent les deux règles si demain 80 % des paquets circulent à forte charge ?

Corrigé. A obtient 0,2 × 90 + 0,8 × 60 = 66 %. B obtient 56 %. Le gain reste de dix points pour toute pondération commune. Pour lui donner un sens causal, il faut aussi comparer des conditions de trafic et des chemins comparables dans chaque groupe.

### À retenir

Avant d’agréger, indiquez quels paquets servent de référence. Retrouvez la pondération à la page 78.

Python · `simpson(0.2)`

[Stanford Encyclopedia of Philosophy · Paradoxe de Simpson](https://plato.stanford.edu/entries/paradox-simpson/)

## Ce que Pearson ne voit pas

Le débit s’écarte de sa consigne. Quatre observations équiprobables donnent les écarts normalisés X = (−1, 0, 1, 0). L’alarme Y vaut 1 dès que l’écart est non nul. On a donc Y = (1, 0, 1, 0). Connaître X suffit pour retrouver Y.

**Deux indicateurs distincts · l’un sans unité, l’autre en bits**

Pearson = 0 · Information mutuelle = 1

### Combien d’incertitude disparaît ?

La moyenne de X vaut zéro. Celle du produit XY vaut aussi zéro, car les deux contributions non nulles se compensent. La covariance, puis la corrélation de Pearson, valent donc zéro. Comparez au contre-exemple de la page 69.

Avant de connaître X, les deux états de Y ont chacun une chance sur deux. L’entropie de Y vaut un bit (p. 93). Une fois X connu, il reste zéro bit d’incertitude sur Y. La différence, appelée information mutuelle, vaut ici un bit.

### Exercice

Remplaçons les quatre alarmes par (0, 1, 0, 1). Que deviennent la corrélation et l’information mutuelle ?

Corrigé. La nouvelle alarme vaut 1 − Y. Les deux états restent équiprobables et X détermine encore parfaitement l’alarme. L’information mutuelle reste à un bit. Le produit de X et de la nouvelle alarme est toujours nul. Pearson reste à zéro.

### À retenir

Le calcul porte sur la loi discrète donnée. Sur un petit échantillon réel, l’estimation dépend notamment du découpage choisi pour les mesures continues.

Python · `information()`

[Shannon (1948) · Théorie de la communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)

## Cent mesures, combien d’informations ?

On relève un délai chaque seconde pendant 100 secondes. La sonde met parfois en cache sa dernière mesure. Si elle répète chaque résultat quatre fois, combien de tirages indépendants reste-t-il pour estimer le délai moyen ?

**Erreur standard de la moyenne en ms · 100 lignes dans chaque cas**

100 tirages = 1,2 · 25 tirages = 2,4 · 10 tirages = 3,79

### Retrouver l’unité indépendante

Supposons que les vrais tirages soient indépendants, de même loi et d’écart-type 12 ms. Avec 100 tirages, l’erreur standard vaut 12 / √100 = 1,2 ms. Copier quatre fois chacun de 25 tirages laisse leur moyenne inchangée. L’erreur standard vaut 12 / √25 = 2,4 ms.

Deux lignes voisines qui répètent une même mesure sont parfaitement dépendantes. Plus généralement, l’autocorrélation décrit le lien linéaire entre une série et sa version décalée dans le temps. Une panne peut ainsi rendre plusieurs minutes successives très semblables.

### Exercice

La sonde ne se met à jour que toutes les dix secondes. Quelle erreur standard faut-il annoncer avec ce modèle de répétition ?

Corrigé. Il reste dix tirages, donc 12 / √10, soit environ 3,79 ms. La formule appliquée aux cent lignes aurait sous-estimé l’incertitude d’un facteur √10.

### À retenir

Sur une trace réelle, vérifiez l’horodatage de la mesure et celui de sa collecte. Sans blocs de copies exactes, diviser arbitrairement l’effectif par dix ne se justifie pas.

Python · `repetitions(12)`

[Hyndman et Athanasopoulos · Autocorrélation](https://otexts.com/fpp3/acf.html)

## Peut-on regarder les résultats chaque soir ?

Une équipe compare deux routes à la fin de chaque journée. Elle souhaite arrêter l’expérience au premier résultat convaincant. Utiliser chaque soir un seuil de 5 % prévu pour une seule analyse expose à davantage de fausses alertes.

**Budget cumulé de fausse alarme en % · plafond global de 5 %**

Jour 1 = 2,5 · Jour 2 = 3,33 · Jour 4 = 4 · Jour 99 = 4,95

### Répartir le risque au fil du temps

Voici une règle simple. Au jour t, attribuez au test le seuil 0,05 / (t × (t + 1)). Il vaut 2,5 % le premier jour et environ 0,83 % le deuxième. Chaque test doit être valide à sa date prévue sous la même hypothèse nulle.

Comme 1 / (t × (t + 1)) = 1 / t − 1 / (t + 1), les termes intermédiaires s’annulent. Après n jours, la somme vaut 0,05 × (1 − 1 / (n + 1)). La probabilité d’au moins une fausse alarme est au plus cette somme, même si les analyses se recouvrent.

### Exercice

Au quatrième soir, la valeur p vaut 0,003. Est-ce suffisant pour arrêter selon cette règle ?

Corrigé. Le seuil du jour vaut 0,05 / 20 = 0,0025. La valeur observée le dépasse. Le budget cumulé de 4 % ne peut pas être dépensé une seconde fois.

### À retenir

Une suite d’intervalles de confiance simultanés vise à couvrir le paramètre à toutes les dates à la fois. La règle ci-dessus illustre le principe de contrôle global avec des tests simples.

Python · `surveillance(0.05)`

[Howard et coll. · Intervalles simultanés dans le temps](https://arxiv.org/abs/1810.08240)

## Un million de prédictions, mille vérifications

Sur un million de sessions, un modèle signale 80 000 incidents. Une équipe peut examiner seulement 1 000 dossiers tirés au hasard. Les opérateurs y trouvent 30 incidents manqués et 10 fausses alertes. Quel taux d’incidents annoncer ?

**Part des sessions avec incident en % · estimation ponctuelle**

Modèle seul = 8 · Après contrôle = 10

### Apprendre des erreurs du modèle

Codons un incident par 1 et une session normale par 0. Pour chaque dossier vérifié, retranchez la prédiction de la vérité observée. Le résultat vaut +1 pour un incident manqué, −1 pour une fausse alerte et zéro pour une décision juste.

La correction moyenne vaut (30 − 10) / 1 000 = 0,02. En l’ajoutant aux 8 % prédits sur la population entière, on obtient 10 %, soit environ 100 000 incidents. Cette forme simple d’inférence assistée par prédiction suppose que les sessions vérifiées représentent la population et que le modèle est fixé avant le contrôle.

### Exercice

Que donneraient 15 incidents manqués et 35 fausses alertes pour le même échantillon de 1 000 dossiers ?

Corrigé. La correction vaut −20 / 1 000. Le taux estimé descend à 6 %. Le signe indique dans quel sens le modèle déforme la fréquence globale.

### À retenir

L’incertitude de la correction provient des dossiers contrôlés. Le million de prédictions n’équivaut pas à un million de diagnostics humains.

Python · `correction(manques=15, faux=35)`

[Angelopoulos et coll. · Inférence assistée par prédiction](https://arxiv.org/abs/2301.09633)

## Qui vérifie les alertes de nuit ?

Le contrôle de la page 99 change. Les opérateurs examinent 900 dossiers en heures creuses et 100 en pointe. La pointe représente pourtant 40 % des sessions. Le modèle a toujours signalé un incident dans 8 % de l’ensemble des sessions.

**Taux estimé en % · même modèle, trois traitements du contrôle**

Brut = 8 · Contrôle non pondéré = 9,5 · Contrôle pondéré = 11

### Corriger dans chaque groupe

En heures creuses, on dénombre neuf incidents manqués de plus que de fausses alertes. La correction est de 9 / 900 = 1 point. En pointe, l’excédent est de six, soit 6 / 100 = 6 points. Les dossiers ont été tirés au hasard dans chacun des deux groupes.

Additionner les excédents donne 15 / 1 000 = 1,5 point. Mais à l’échelle du réseau, la correction vaut 0,6 × 1 + 0,4 × 6 = 3 points. L’estimation passe donc de 8 à 11 %. On retrouve la méthode de la page 78 appliquée aux erreurs.

### Exercice

Que deviendrait le calcul si les contrôleurs ne vérifiaient que les alertes émises par le modèle ?

Corrigé. Les fausses alertes seraient visibles. Les incidents manqués resteraient invisibles. Aucun poids fini ne répare une probabilité de sélection nulle. Il faut réserver une partie du budget aux sessions sans alerte.

### À retenir

Cette pondération corrige un plan de collecte connu. La méthode PPI++ citée ci-dessous traite une autre question, celle du poids à donner aux prédictions selon leur utilité statistique.

Python · `audit(0.4)`

[Angelopoulos et coll. · PPI++](https://arxiv.org/abs/2311.01453)

# Apprendre, expliquer et quantifier l’incertitude

## Pourquoi la prévision reste-t-elle incertaine ?

Deux modèles plausibles prévoient un délai moyen de 10 ou de 14 ms pour la même charge. On leur attribue ici le même poids. Chacun prévoit une variance de 9 ms² autour de sa propre moyenne. Quelle dispersion doit-on attendre en combinant leurs prévisions ?

**Décomposition de la variance prédictive en ms²**

Dans les modèles = 9 · Entre les modèles = 4 · Total = 13

### Deux écarts à distinguer

La moyenne commune vaut (10 + 14) / 2 = 12 ms. Chaque centre se trouve à 2 ms de cette moyenne. La moyenne des carrés de ces écarts vaut donc 4 ms². À cette variance entre modèles s’ajoute la variance moyenne dans chaque modèle, soit 9 ms².

Pour le voir, écrivez un délai moins 12 comme la somme de deux écarts, l’un au centre choisi et l’autre de ce centre à 12. Dans le carré du total, le terme croisé a une moyenne nulle car le premier écart est centré dans chaque modèle.

### Exercice

Les deux modèles finissent par prévoir 12 ms tout en conservant la même variance interne. Quelle incertitude subsiste ?

Corrigé. La variance entre modèles tombe à zéro. La variance totale reste de 9 ms², soit un écart-type de 3 ms. Auparavant, il valait √13, environ 3,61 ms.

### À retenir

La dispersion interne représente ici la variabilité des requêtes. Le désaccord entre modèles donne un indice d’incertitude liée aux connaissances. Deux modèles peuvent aussi partager la même erreur.

Python · `incertitude((12, 12))`

[Kendall et Gal · Deux formes d’incertitude](https://arxiv.org/abs/1703.04977)

## Comparer deux probabilités avec le score de Brier

Sur quatre minutes, une seule présente une congestion. Trois systèmes annoncent respectivement 25, 50 et 75 % de risque à chaque minute. Comment récompenser une prévision prudente quand le résultat observé est toujours zéro ou un ?

**Score de Brier · une petite valeur est préférable**

Prévision 25 % = 0,1875 · Prévision 50 % = 0,25 · Prévision 75 % = 0,4375

### Mettre la probabilité à l’épreuve

Le score de Brier est la moyenne des carrés des différences entre la probabilité annoncée et l’indicateur de l’événement. Pour 25 %, la minute congestionnée coûte (1 − 0,25)² et chacune des trois autres coûte 0,25². La moyenne vaut 0,1875.

Pour une fréquence réelle p et une prévision constante q, la perte moyenne théorique est p × (1 − q)² + (1 − p) × q². En développant, on obtient p × (1 − p) + (q − p)². La première partie est fixe. La seconde est minimale lorsque q = p.

### Exercice

Un système prédit toujours 50 %. Son score change-t-il si trois minutes sur quatre deviennent congestionnées ?

Corrigé. Chaque résultat coûte 0,5² = 0,25. Le score reste donc à 0,25. En revanche, la prévision constante optimale sur cette nouvelle série passe à 75 %.

### À retenir

Le score combine plusieurs qualités. Pour vérifier précisément la calibration, regroupez aussi les prévisions proches et comparez-les aux fréquences observées, comme à la page 34.

Python · `brier()`

[Documentation scikit-learn · Calibration des probabilités](https://scikit-learn.org/stable/modules/calibration.html)

## Construire un intervalle de prédiction conforme

Un modèle déjà entraîné prévoit 25 ms pour la prochaine requête. Sur neuf requêtes de calibration, distinctes de celles utilisées pour apprendre, les erreurs absolues triées en ms valent 1, 1, 2, 3, 4, 5, 6, 7 et 9. Quel intervalle proposer pour viser 90 % de couverture ?

**Délai en ms · bornes et centre de la prévision**

Borne basse = 16 · Prévision = 25 · Borne haute = 34

### Compter aussi la prochaine erreur

Avec n erreurs de calibration, multipliez n + 1 par la couverture visée et arrondissez à l’entier supérieur. Ici, 10 × 0,90 = 9. La neuvième erreur vaut 9 ms. En ajoutant et retranchant ce rayon à 25 ms, on obtient l’intervalle [16, 34] ms.

Si les dix erreurs sont échangeables, leur loi ne change pas quand on permute leurs positions. Sans égalités, la nouvelle erreur a alors une chance sur dix d’occuper chaque rang. Elle dépasse le maximum des neuf autres dans un cas sur dix. Les égalités peuvent rendre la couverture plus grande.

### Exercice

Quel intervalle obtient-on avec une cible de 80 % ? Peut-on viser 95 % avec un rayon fini par cette même règle ?

Corrigé. À 80 %, on prend le rang 8, soit 7 ms, et on obtient [18, 32] ms. À 95 %, le rang demandé est 10. Les neuf valeurs ne fournissent pas ce rayon. Il faut davantage de données pour obtenir une borne finie par cette méthode.

### À retenir

La garantie porte sur une nouvelle observation en moyenne sur les tirages de calibration et de test. Une succession de requêtes dépendantes demande un examen particulier.

Python · `conforme(alpha=0.2)`

[Angelopoulos et Bates · Introduction à la prédiction conforme](https://arxiv.org/abs/2107.07511)

## 90 % de couverture, mais pour qui ?

Deux méthodes donnent des intervalles de délai pour les mêmes cent requêtes. Il y a 90 requêtes ordinaires et 10 prioritaires. Chaque méthode couvre exactement 90 délais. Laquelle utiliser sur le trafic prioritaire ?

**Couverture observée en % · O pour ordinaire, P pour prioritaire**

A · O = 90 · A · P = 90 · B · O = 100 · B · P = 0

### Regarder les sous-groupes

La méthode A couvre 81 des 90 requêtes ordinaires et 9 des 10 prioritaires. La méthode B couvre les 90 ordinaires, mais aucune prioritaire. Pour B, la moyenne pondérée vaut 0,9 × 100 % + 0,1 × 0 % = 90 %. Elle masque une défaillance complète sur la classe rare.

La couverture marginale de la page 103 concerne une observation prise dans le mélange. Elle ne s’étend pas automatiquement à chaque catégorie, encore moins à chaque charge précise.

### Exercice

Demain, 40 % des requêtes sont prioritaires. En supposant les taux par groupe inchangés, quelles couvertures globales attend-on ?

Corrigé. Pour A, le taux reste à 90 %. Pour B, seuls les 60 % de requêtes ordinaires sont couverts. Le changement de composition suffit à expliquer la chute.

### À retenir

Vérifiez aussi la largeur des intervalles. Couvrir tout délai possible présente peu d’intérêt pour décider. Dix requêtes prioritaires donnent une estimation fragile, même avec neuf succès.

Python · `couverture()`

[Barber et coll. · Limites de la couverture conditionnelle](https://arxiv.org/abs/1903.04684)

## Adapter la marge quand le trafic évolue

À chaque minute, un modèle prévoit le délai à venir. L’opérateur lui ajoute une marge de chaque côté. Une marge fixe devient trop étroite pendant une pointe. Comment la modifier progressivement, une fois le vrai délai connu ?

**Rayon en ms · trois erreurs absolues de 8, 6 et 3 ms**

Départ = 5 · Après 8 ms = 6,8 · Après 6 ms = 6,6 · Après 3 ms = 6,4

### Une règle de retour simple

Partons d’un rayon de 5 ms et visons 10 % de délais hors intervalle. À chaque résultat, codez le dépassement par 1 et la couverture par 0. Ajoutez au rayon 2 ms multipliées par cet indicateur moins 0,1, sans descendre sous zéro.

La première erreur vaut 8 ms. Elle dépasse 5 ms et élargit la marge de 2 × 0,9 = 1,8 ms. La suivante vaut 6 ms, désormais dans la marge de 6,8 ms. Le rayon diminue de 0,2 ms. Après 3 ms d’erreur, il redescend encore à 6,4 ms.

### Exercice

Pourquoi augmenter de 1,8 ms mais diminuer de seulement 0,2 ms ?

Corrigé. Un dépassement et neuf couvertures donnent 1,8 − 9 × 0,2 = 0 ms de variation totale si la borne zéro ne s’active pas. La règle équilibre les deux effets à la fréquence visée.

### À retenir

Cette illustration ne donne aucune garantie pour la prochaine minute. Les méthodes conformes en ligne distinguent le contrôle à long terme de garanties conditionnelles plus exigeantes.

Python · `adaptation(pas=2)`

[Areces et coll. (ICML 2025) · Prédiction conforme en ligne](https://proceedings.mlr.press/v267/areces25a.html)

## Pourquoi le modèle annonce-t-il 26 ms ?

Un modèle prévoit 10 ms pour une situation de référence. Avec la charge du moment seule, il annonce 16 ms. Avec la longueur de file seule, 14 ms. Avec les deux, 26 ms. Comment répartir les 16 ms supplémentaires ?

**Prévision et contributions en ms · les trois premières valeurs s’additionnent**

Référence = 10 · Charge = 9 · File = 7 · Prévision = 26

### Changer l’ordre des variables

Si la charge est introduite en premier, elle ajoute 16 − 10 = 6 ms. Si la file est déjà présente, la charge ajoute 26 − 14 = 12 ms. La moyenne sur les deux ordres donne une contribution de 9 ms.

La file apporte 14 − 10 = 4 ms quand elle vient en premier et 26 − 16 = 10 ms quand elle vient en second. Sa contribution moyenne vaut 7 ms. On retrouve bien 10 + 9 + 7 = 26 ms. C’est le principe des valeurs de Shapley avec deux variables.

### Exercice

Le modèle combiné annonce maintenant 20 ms, les trois autres valeurs restant inchangées. Que deviennent les contributions ?

Corrigé. La charge apporte 6 ms dans les deux ordres et la file 4 ms. Les contributions s’additionnent sans interaction supplémentaire. Dans le premier exemple, les 6 ms d’interaction étaient partagées à parts égales.

### À retenir

Ces calculs expliquent une sortie du modèle relativement à une référence choisie. En présence de variables liées, remplacer l’une sans l’autre peut décrire une situation irréaliste. Une contribution ne mesure pas un effet causal.

Python · `contributions(ensemble=20)`

[Lundberg et Lee · Contributions des variables](https://arxiv.org/abs/1705.07874)

## Apprendre en cachant une mesure

Une sonde conserve des millions de délais mais aucun diagnostic de panne. Peut-on déjà apprendre quelque chose de cette trace ? Prenons des paires consécutives en ms, (8, 10), (12, 14) et (15, 17). Cachons temporairement la seconde valeur de chaque paire.

**Nouvelle paire en ms · seconde valeur révélée après la prévision**

Première mesure = 18 · Reconstruction = 20 · Valeur cachée = 21

### Fabriquer la cible à partir des données

On demande au modèle de retrouver la valeur masquée en ajoutant une constante à la première. Pendant l’apprentissage, la valeur cachée sert à mesurer l’erreur. Les trois différences valent 2 ms. Leur moyenne vaut 2 ms, le décalage qui minimise la somme des erreurs au carré.

Sur une autre paire qui commence à 18 ms, le modèle prévoit donc 20 ms. La sonde révèle ensuite 21 ms. L’erreur absolue vaut 1 ms. L’apprentissage est dit auto-supervisé parce que les cibles proviennent de la trace elle-même.

### Exercice

Quelle erreur aurait faite la règle qui répète simplement le premier délai ? A-t-on démontré que notre modèle reconnaît une panne ?

Corrigé. La répétition aurait donné 18 ms, soit 3 ms d’erreur. Ce gain porte sur une seule reconstruction. Pour évaluer la détection de pannes, il faut des diagnostics indépendants et une comparaison sur des périodes réservées.

### À retenir

Des modèles plus riches masquent des segments entiers. Si le but est de prévoir en ligne, vérifiez que les observations futures restent inaccessibles au moment de la décision.

Python · `masquage()`

[Nie et coll. · Apprentissage de séries par segments](https://arxiv.org/abs/2211.14730)

## Apprendre sur plusieurs sites sans réunir les traces

Le site A traite 80 requêtes de délai moyen 10 ms. Le site B en traite 20 de délai moyen 30 ms. Chacun ajuste une prévision constante sur ses propres observations. Quel paramètre commun le coordinateur doit-il calculer ?

**Délai en ms · deux objectifs différents**

Site A = 10 · Site B = 30 · Par site = 20 · Par requête = 14

### Choisir ce que l’on veut moyenner

Une voix par site donne (10 + 30) / 2 = 20 ms. Une voix par requête donne (80 × 10 + 20 × 30) / 100 = 14 ms. Les sites peuvent transmettre leur effectif et leur moyenne, en gardant les observations individuelles sur place.

Dans cet exemple, la moyenne pondérée des paramètres retrouve exactement la constante optimale sur toutes les données. En apprentissage fédéré, les sites peuvent aussi entraîner localement un modèle commun puis envoyer des mises à jour. Pour un réseau de neurones, la même égalité n’est généralement pas assurée.

### Exercice

Le site A est indisponible pendant un tour. Quel résultat fournit le site B ? Peut-on l’annoncer pour les cent requêtes ?

Corrigé. Le résultat disponible est 30 ms. Il décrit seulement les vingt requêtes du site B. Sans hypothèse ni mesure récente pour A, l’estimation globale n’est plus identifiable avec les seules observations de ce tour.

### À retenir

La conservation locale des traces ne garantit pas la confidentialité des mises à jour. Il faut étudier séparément les informations qu’elles peuvent révéler.

Python · `federation(80, 20)`

[McMahan et coll. · Apprentissage fédéré](https://proceedings.mlr.press/v54/mcmahan17a.html)

# Évaluer l’intelligence artificielle en conditions réelles

## Quelle prévision faut-il battre ?

À 8 h, le dernier débit reçu vaut 10 mégabits par seconde (Mbit/s). On prévoit les quatre prochaines minutes sans mise à jour intermédiaire. Les observations futures, révélées après le calcul, valent 12, 18, 24 et 18 Mbit/s.

**Erreur absolue moyenne en Mbit/s · une petite valeur est préférable**

Dernière valeur = 8 · Même heure hier = 1 · Modèle candidat = 1,5

### Deux références accessibles à 8 h

La persistance répète 10 quatre fois. Ses erreurs absolues valent 2, 8, 14 et 8. Leur moyenne vaut 8 Mbit/s. Une seconde règle reprend les quatre mesures du même créneau de la veille, soit 11, 17, 22 et 18. Ses erreurs valent 1, 1, 2 et 0, soit 1 Mbit/s en moyenne.

Un modèle propose 13, 16, 23 et 16. Ses erreurs valent 1, 2, 1 et 2, soit 1,5 Mbit/s en moyenne. Il bat la première règle. La seconde reste meilleure sur ce créneau.

### Exercice

Quelle réduction relative de l’erreur annoncer si l’on compare le modèle à la persistance ? Et à la veille ?

Corrigé. Face à la persistance, la réduction vaut (8 − 1,5) / 8 = 81,25 %. Face à la veille, l’erreur augmente de 50 %. Le choix de la référence change le message.

### À retenir

Conservez le même horizon et les mêmes informations disponibles pour tous les candidats. Répétez la comparaison sur plusieurs jours avant de choisir.

Python · `reference()`

[Hyndman et Athanasopoulos · Prévisions de référence](https://otexts.com/fpp3/simple-methods.html)

## Un modèle préentraîné sur un réseau inconnu

Un modèle de fondation temporel a appris sur de nombreuses séries. On l’utilise sur un nouveau site en lui fournissant son historique récent, sans ajuster ses paramètres. C’est une évaluation par transfert direct, souvent appelée « zero-shot ».

**Erreur moyenne fictive en Mbit/s · 25 % des fenêtres en pointe**

Veille = 4 · Modèle préentraîné = 3,25 · Persistance = 4,5

### Évaluer par régime de trafic

En période calme, les erreurs moyennes sont de 2 pour la veille, 3 pour le modèle et 4 pour la persistance. En pointe, elles valent respectivement 10, 4 et 6 Mbit/s. Avec un quart des fenêtres en pointe, le modèle obtient 0,75 × 3 + 0,25 × 4 = 3,25 Mbit/s.

La référence de la veille obtient 0,75 × 2 + 0,25 × 10 = 4 Mbit/s. Le modèle gagne sur le mélange choisi grâce aux pointes. Les chiffres servent à comprendre le protocole. Aucun modèle réel n’a été exécuté pour cet exemple.

### Exercice

À partir de quelle proportion de pointes le modèle devance-t-il la veille ?

Corrigé. Si cette proportion vaut p, la veille atteint 2 + 8p et le modèle 3 + p. Le modèle gagne quand 7p > 1, soit au-delà d’environ 14,3 % de pointes.

### À retenir

Le banc d’essai TIME distingue les tâches et les formes de série. Pour parler de réseau inédit, vérifiez aussi si les séries de test ont pu servir au préentraînement. Si le corpus est inconnu, cette indépendance reste à établir.

Python · `transfert(0.10)`

[Qiao et coll. (ICML 2026) · TIME](https://proceedings.mlr.press/v306/qiao26g.html)

## La prévision qui connaissait déjà la réponse

Cinq mesures successives de débit reçu valent 10, 14, 18, 22 et 26 Mbit/s. Une règle utilise deux valeurs pour prévoir la suivante. Un changement d’indice divise son erreur par trois sans améliorer sa capacité à prévoir.

**Erreur absolue moyenne en Mbit/s · trois dates de test**

Historique seul = 6 · Avec fuite = 2

### Tracer la frontière du temps

Pour prévoir 18, on dispose de 10 et 14. Leur moyenne vaut 12. Pour prévoir 22, on utilise 14 et 18, puis pour prévoir 26, on utilise 18 et 22. Les trois erreurs absolues valent 6 Mbit/s.

Un décalage d’une ligne inclut la cible dans chaque fenêtre. Les moyennes deviennent 16, 20 et 24. L’erreur tombe à 2. Cette fuite est facile à rater si les colonnes portent seulement le nom de la date à prévoir.

### Exercice

Supposons que la mesure de 14 soit disponible avec une minute de retard. Peut-on encore l’utiliser lors de la première décision, prise juste après la minute correspondante ?

Corrigé. Non. La date de mesure précède la décision, mais sa date de disponibilité la suit. Il faut décaler la fenêtre ou renoncer à cette prévision. Le test doit reproduire les délais de collecte réels.

### À retenir

Pour une validation chronologique, avancez la date de décision pas à pas. À chaque date, ajustez aussi les transformations, par exemple la normalisation, sur le seul passé disponible.

Python · `fuite()`

[Hyndman et Athanasopoulos · Validation temporelle](https://otexts.com/fpp3/tscv.html)

## Repérer une hausse persistante du délai

Un lien présente un délai habituel de 10 ms. Les six mesures suivantes valent 10, 9, 12, 14, 15 et 14 ms. On veut réagir à une hausse durable tout en tolérant un léger écart. Construisons une somme cumulée à remise à zéro, appelée CUSUM.

**Excès cumulé en ms · seuil fixé à 8 ms**

1 = 0 · 2 = 0 · 3 = 1 · 4 = 4 · 5 = 8 · 6 = 11

### Conserver la mémoire des écarts

Partons de zéro. À chaque mesure, ajoutons le délai moins la référence de 10 ms et moins une marge de 1 ms. Si le résultat devient négatif, revenons à zéro. Les deux premières mesures laissent le compteur à zéro. La troisième ajoute 12 − 11 = 1 ms.

La quatrième ajoute 3 ms et la cinquième 4 ms. Le cumul atteint alors 8 ms et déclenche la première alerte. Le graphique poursuit le calcul après le signal pour rendre la trajectoire visible.

### Exercice

Avec une marge de 2 ms et le même seuil, cette série déclencherait-elle une alerte ?

Corrigé. Les trois premières mesures laissent le compteur à zéro. Les suivantes ajoutent 2, 3 et 2 ms. Le cumul finit à 7 ms, sous le seuil. Une marge accrue peut retarder la détection.

### À retenir

Le seuil de cet exemple est pédagogique. Pour le choisir, mesurez sur des périodes stables le temps moyen entre fausses alertes, puis le retard de détection sur des ruptures connues.

Python · `rupture(marge=2)`

[NIST · Cartes de contrôle par sommes cumulées](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm)

## Combien d’énergie pour mille prévisions ?

Deux modèles calculent les mêmes mille prévisions sur la même machine. Le modèle A mobilise 100 watts pendant 60 secondes. Le modèle B mobilise 160 watts pendant 90 secondes. La machine au repos consomme 40 watts. Ces puissances moyennes sont fictives.

**Énergie supplémentaire en wattheures pour mille prévisions**

Modèle A = 1 · Modèle B = 3

### Préciser le périmètre du compteur

Un watt est une puissance. Un wattheure (Wh) est l’énergie consommée à puissance constante de 1 watt pendant une heure. Pour calculer les Wh à partir de secondes, multipliez la puissance moyenne par la durée puis divisez par 3 600.

L’énergie totale de A vaut 100 × 60 / 3 600 = 1,67 Wh environ. Pour B, elle vaut 4 Wh. Si la machine serait restée allumée sans ces calculs, on peut aussi isoler le supplément en soustrayant les 40 watts de repos pendant chaque exécution.

### Exercice

Combien d’énergie supplémentaire représente une prévision moyenne avec chaque modèle ?

Corrigé. Les lots consomment en supplément 60 × 60 / 3 600 = 1 Wh et 120 × 90 / 3 600 = 3 Wh. Diviser par mille donne 1 et 3 milliwattheures par prévision.

### À retenir

Pour une comparaison réelle, fixez le matériel, la longueur de l’historique, l’horizon, le nombre de séries et le traitement du démarrage. Mesurez séparément le coût de l’entraînement si vous l’incluez.

Python · `energie(repos=40)`

[Guibert et coll. (2026) · Précision et énergie](https://proceedings.mlr.press/v309/guibert26a)

## La médiane respecte le délai, et les autres ?

Chaque prévision doit être prête en 50 ms au plus. Sur 100 requêtes, A répond 90 fois en 20 ms et 10 fois en 80 ms. B répond 99 fois en 35 ms et une fois en 60 ms. Les deux médianes sont donc inférieures à la limite.

**Réponses hors délai en % · limite de 50 ms incluse**

Modèle A = 10 · Modèle B = 1

### Compter les échéances manquées

Le modèle A a la meilleure médiane, mais sa proportion de retards vaut 10 / 100 = 10 %. Pour B, elle vaut 1 / 100 = 1 %. Si l’objectif est de servir au moins 99 % des requêtes à temps sur ce lot, seul B le satisfait.

En reprenant la convention de la page 70, le 95e centile est la valeur de rang 95 après tri. Il vaut 80 ms pour A et 35 ms pour B. Même ce dernier chiffre ne révèle pas le retard de la requête la plus lente.

### Exercice

Que devient le classement si la limite passe à 30 ms ?

Corrigé. A conserve 90 réponses à temps. B n’en a plus aucune, puisque sa réponse la plus rapide prend 35 ms. Une exigence différente inverse le choix.

### À retenir

Chronométrez de la réception des données à la disponibilité de la décision, y compris les files d’attente. Cent essais ne suffisent pas à établir une garantie pour les futurs utilisateurs.

Python · `echeance(30)`

[Dean et Barroso · Latence des requêtes les plus lentes](https://research.google/pubs/the-tail-at-scale/)

## Choisir entre précision et consommation

Quatre modèles prévoient le débit sur le même lot de mille cas. Chaque couple indique l’erreur absolue moyenne en Mbit/s puis l’énergie supplémentaire en Wh. A donne (4, 1), B (3, 3), C (5, 2) et D (2, 6). Les deux quantités sont à minimiser.

**Erreur verticale en Mbit/s · énergie horizontale en Wh**

A (4, 1) · B (3, 3) · C (5, 2) · D (2, 6)

### Éliminer les choix dominés

Le modèle A commet moins d’erreur que C et dépense moins d’énergie. On dit que A domine C. Plus généralement, un choix en domine un autre s’il fait au moins aussi bien sur chaque critère et strictement mieux sur au moins un.

A, B et D forment le front de Pareto de cet ensemble. Passer de A à B réduit l’erreur de 1 Mbit/s pour 2 Wh supplémentaires. Passer de B à D réduit encore l’erreur de 1 Mbit/s, cette fois pour 3 Wh supplémentaires.

### Exercice

Vous disposez de 3 Wh au maximum et souhaitez minimiser l’erreur. Quel modèle retenir ? Et si l’erreur ne peut dépasser 2,5 Mbit/s ?

Corrigé. Avec 3 Wh, B offre la plus petite erreur admissible. Pour respecter 2,5 Mbit/s, seul D convient. Si les deux contraintes sont simultanées, aucun candidat ne convient.

### À retenir

Avec des mesures bruitées, répétez les essais avant de déclarer une domination. Une différence plus petite que l’incertitude de mesure mérite une vérification.

Python · `front()`

[Guibert et coll. (2026) · Comparaison de modèles temporels](https://proceedings.mlr.press/v309/guibert26a)

## Choisir une règle avant le déploiement

Sur mille minutes réservées au test, vingt congestions ont été confirmées. La règle silencieuse les manque toutes. A produit 12 fausses alertes et manque 6 congestions. B produit 24 fausses alertes et en manque 2. Les règles sont figées avant le test.

**Coût total en unités · une omission coûte cinq fausses alertes**

Silence = 100 · Règle A = 42 · Règle B = 34

### Rendre la décision vérifiable

Une fausse alerte coûte une unité. Une omission en coûte cinq. Le silence coûte donc 100 unités, A coûte 12 + 5 × 6 = 42 et B coûte 24 + 5 × 2 = 34. Ces résultats supposent que les alertes arrivent à temps. Il faut compter les retards comme le prévoit le contrat de service.

Si le coût d’une omission vaut c, B devient préférable à A lorsque 24 + 2c < 12 + 6c. En retranchant 12 et 2c, on obtient 12 < 4c, donc c > 3. À trois unités, les deux règles sont à égalité.

### Exercice

Si une omission coûte deux unités, faut-il garder B ? Que manque-t-il pour affirmer que le gain se reproduira sur un autre site ?

Corrigé. Le silence coûte 40, A coûte 24 et B coûte 28. A gagne sur ce lot. Les seuls totaux ne disent pas quelles erreurs sont communes aux deux règles. Gardez les décisions appariées, puis répétez l’évaluation sur des sites et périodes indépendants.

### À retenir

Pour conclure, consignez la population visée, la règle de référence, l’horizon, le coût des erreurs, les limites de délai et d’énergie ainsi que la condition qui déclenchera une nouvelle évaluation.

Python · `decision(cout=2)`

[Qiao et coll. (ICML 2026) · Évaluer selon la tâche](https://proceedings.mlr.press/v306/qiao26g.html)
