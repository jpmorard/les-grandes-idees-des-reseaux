# Six questions à défendre au tableau

Choisissez une question. Prenez deux minutes pour chercher, puis trois pour expliquer au tableau. Cachez la page suivante. À deux, le partenaire ne donne l’indication qu’après une première tentative.

## 1   Deux colonnes presque pareilles

Une matrice a pour colonnes (1, 2) et (2, 4 + t). Pour quelles valeurs de t peut-on retrouver les deux coefficients d’un mélange ? Un petit t non nul suffit-il pour obtenir une mesure précise ?

> Essayez de soustraire deux fois la première ligne à la seconde.

## 2   Une transposée oubliée

Une couche envoie deux entrées vers trois sorties. Son erreur est un vecteur de trois nombres. Comment remonter vers les deux dérivées de la perte quadratique divisée par deux ?

> Annoncez les dimensions avant de multiplier.

## 3   La quatrième requête

On a observé trois succès. Un collègue garantit le quatrième. Donnez un contre-exemple et expliquez pourquoi la valeur 1/5 exige une hypothèse supplémentaire.

> Une pièce équilibrée peut donner trois faces de suite.

## 4   Un minimum sans dérivée

Sous la contrainte x + y = 2, minimisez le carré de x plus le carré de y. Produisez une borne et un point qui l’atteint.

> Développez le carré de la différence.

## 5   Un test de mille lignes

Chaque observation d’un test de cent requêtes indépendantes a été copiée dix fois. La fréquence d’erreur change-t-elle ? Et la précision de l’estimation ?

> Regroupez les indicateurs identiques dans la somme.

## 6   Deux capteurs

Une alerte se déclenche quand deux bits indépendants et équilibrés sont égaux. Quel gain d’information apporte un seul bit ? Et les deux ?

> Écrivez les quatre couples avant tout calcul.

# Six réponses et leurs points délicats

## 1   Retrouver les coefficients · pages 196 et 197

Si les deux sorties valent u et v, la soustraction donne t fois le second coefficient égal à v - 2u. Pour t non nul, on le retrouve puis on déduit le premier. Un écart de 0,01 sur v déplace le second coefficient de 10 quand t vaut 0,001. Pour t nul, il n’y a aucune solution si v diffère de 2u, une infinité sinon.

## 2   Retrouver le sens du produit · page 200

La jacobienne a trois lignes et deux colonnes. Pour la première entrée, on additionne trois produits de l’erreur par la première colonne. On recommence avec la seconde. La transposée, de taille deux par trois, accomplit ces deux opérations.

## 3   Distinguer estimation et prédiction · page 208

Avec une chance sur deux d’échouer à chaque fois et des essais indépendants, trois succès ont une probabilité de 1/8. Le prochain échec reste possible. La prédiction 1/5 repose sur un autre modèle où la probabilité commune est inconnue, de loi uniforme au départ, avec des essais indépendants quand on la fixe.

## 4   Atteindre la borne · pages 203 et 204

$$x^2+y^2=\frac{(x+y)^2+(x-y)^2}{2}\geq 2$$

Pour obtenir 2, il faut et il suffit d’avoir x = y, ce qui donne (1, 1). La condition d’égalité démontre aussi l’unicité.

## 5   Compter les observations indépendantes · page 212

Chaque erreur compte dix fois dans un total dix fois plus grand. La fréquence est identique pour tout tirage. Sa variance est donc identique elle aussi. Le calcul qui divise par mille traite à tort les copies comme indépendantes.

## 6   Changer le sens de la cible · page 210

Les alertes pour 00, 01, 10 et 11 valent 1, 0, 0 et 1. Chaque bit laisse deux cas équiprobables avec des réponses opposées, donc un gain nul. Le couple révèle la réponse, donc un gain d’un bit. Inverser les étiquettes du ou exclusif conserve ces quantités.

# Une épreuve sur des données inédites

## Énoncé à donner au lecteur

Un service prévoit un délai en fonction de la charge x. Pour x égal à 1, 2 et 3, les trois délais mesurés sont 4, 9 et 8 ms. Un premier modèle prévoit 2x + 3 ms. Un second prévoit la moyenne des trois mesures. Une période de pointe, gardée à part, donne 18 et 24 ms pour x égal à 4 et 5.

Accordez-vous vingt minutes sans corrigé ni programme. Avant de calculer, notez quelle comparaison vous attendez en pointe. Conservez votre réponse initiale si vous la rectifiez.

## 1   Ajuster et prouver · trois points

Calculez les résidus de la première droite. Vérifiez qu’ils sont orthogonaux aux deux colonnes utiles. Justifiez le minimum et son unicité.

## 2   Comparer sur une même cible · trois points

Calculez pour chaque règle l’erreur absolue moyenne en pointe. Un contrat impose au plus 5 ms sur cette période. Laquelle retenez-vous ?

## 3   Changer de question · deux points

L’opérateur déclenche une alerte si le délai dépasse strictement 8 ms. Écrivez les trois étiquettes d’entraînement puis donnez la meilleure probabilité constante pour la perte logarithmique.

## 4   Faire préciser une affirmation · deux points

Une note affirme que la meilleure droite restera optimale demain. Donnez une hypothèse à contrôler et proposez un test réalisable. Indiquez la page du guide qui vous aide à formuler votre objection.

> Notez séparément le temps de recherche de la page, les demandes d’aide et les calculs faits sans indication. Donnez ensuite la page suivante à un autre lecteur pour la correction.

# Corriger l’épreuve et organiser une relecture

## Corrigé de la page 229

La droite donne 5, 7 et 9. Les résidus (-1, 2, -1) ont une somme nulle et leur produit scalaire avec (1, 2, 3) est nul. Comme à la page 194, tout déplacement ajoute son carré à 6 ms². Les colonnes sont indépendantes. Attribuez un point pour les résidus, un pour les deux produits et un pour la preuve.

En pointe, les prévisions 11 et 13 donnent des erreurs de 7 et 11, soit 9 ms en moyenne. La constante 7 donne des erreurs de 11 et 17, soit 14 ms en moyenne. Aucune règle ne respecte le contrat. Comptez un point par moyenne et un pour la décision.

Les étiquettes sont 0, 1, 0 et la meilleure probabilité est 1/3 par la page 193. Un point par résultat. Accordez enfin un point pour une hypothèse justifiée, par exemple la stabilité des délais à charge égale, et un pour un contrôle sur une autre journée couvrant la pointe, en lien avec la page 173.

## Relecture scientifique indépendante

Confiez à une personne du domaine les énoncés et les sources de la page 226. Faites-lui retrouver la preuve sur papier avant d’ouvrir les solutions. Pour chaque objection, consignez l’édition, la page, l’hypothèse concernée, le calcul indépendant, la correction proposée et le résultat de la nouvelle vérification. Vérifiez aussi les cas limites et les unités.

## Essai auprès des lecteurs

Faites chercher la même notion à un débutant et à un lecteur de prépa. Notez le premier mot bloquant, le chemin dans l’index et la première aide demandée. Après une semaine, changez les délais en ajoutant 3 ms et déplacez aussi le seuil de 3 ms. Les résidus et les étiquettes doivent rester identiques si l’on adapte les deux prévisions. Comparez les explications avant et après l’aide.

La note sur dix décrit cette seule épreuve. Un avis scientifique exige le compte rendu du relecteur. Un effet pédagogique demande des résultats observés auprès de lecteurs.

# Deux défis dans l’esprit des Olympiades

Cherchez chaque problème avant d’utiliser l’indication. Ces variantes inédites transposent au choix d’un détecteur et au classement de signaux deux idées des sujets de Nantes et de Versailles présentés page 228.

## 1   Quel détecteur gagne ?

Sur les alertes lancées, la fraction de vrais cas est la précision p. Sur les vrais cas, la fraction retrouvée est le rappel r. Le détecteur A obtient p = 0,9 et r = 0,1. Le détecteur B obtient p = r = 0,4.

Un jury compare les moyennes arithmétiques. Un autre attribue le score F1, moyenne harmonique de la précision et du rappel. Les deux jurys choisissent-ils le même détecteur ?

$$M=\frac{p+r}{2},\qquad G=\sqrt{pr},\qquad F_1=\frac{2pr}{p+r}$$

Pour p et r strictement positifs, rangez ces trois nombres sans choisir d’exemple. Dans quel cas les trois jurys, en ajoutant celui qui retient la moyenne géométrique G, donneraient-ils la même note à un détecteur ?

> Comparez M et G par un carré. Calculez ensuite le produit de M et de F1.

## 2   Un classement imposé ?

Une sonde produit trois bits. Deux mots qui diffèrent aux trois positions doivent recevoir des classes opposées, 0 ou 1. Le mot 000 est classé 0 et le mot 001 est classé 1. Combien de règles sur les huit mots respectent ces indications ? Peut-on décider en lisant un seul bit ? Trouvez aussi une règle qui utilise les trois bits. Que prédit chacune pour 010 ? Les deux exemples permettent-ils de les départager ?

Une équipe transforme les décisions en probabilités de la classe 1. Elle donne 0,1 aux mots classés 0 et 0,9 aux autres. Une seconde équipe choisit 0,4 et 0,6 pour les mêmes classes. Leur classement permet-il de choisir la prévision la mieux calibrée ?

> Associez chaque mot à son complément. Puis imaginez dix observations dans le groupe classé 1.

## Pour aller plus loin

Ajoutons un quatrième bit. Les mots 0000 et 0001 sont toujours classés 0 et 1. Combien de règles restent possibles ? Que devient la règle qui compte la parité du nombre de 1 ?

# Deux solutions et une question de mesure

## 1   Ce que la moyenne récompense

Pour A, les trois valeurs M, G et F1 valent 0,5, 0,3 et 0,18. Pour B, elles valent toutes 0,4. Le jury de la moyenne arithmétique préfère A. Les deux autres préfèrent B. Voici une preuve qui explique la pénalité liée au déséquilibre.

$$M-G=\frac{(\sqrt{p}-\sqrt{r})^2}{2}\geq 0,\qquad M F_1=G^2$$

Puisque M est au moins égal à G et que G est positif, le quotient du carré de G par M ne peut dépasser G. On obtient donc F1 au plus égal à G, lui-même au plus égal à M. Les trois nombres coïncident exactement quand p = r.

Un détecteur peut donc gagner en moyenne arithmétique tout en manquant neuf cas sur dix. Pour choisir en exploitation, il reste à connaître le coût d’une omission et celui d’une fausse alerte.

## 2   Le nombre de règles compatibles

Les paires sont (000, 111), (001, 110), (010, 101) et (011, 100). La classe du premier mot de chaque paire détermine celle du second. Les deux premières paires sont fixées. Les deux suivantes laissent chacune deux choix indépendants. Il y a donc quatre règles.

Deux règles conviennent. L’une lit le dernier bit. L’autre répond 1 quand le nombre de 1 est impair. Inverser les trois bits change cette parité. Pour 010, la première prédit 0 et la seconde prédit 1. Toutes deux ont réussi sur 000 et 001. Ces deux exemples ne permettent donc pas de les départager.

## Biais inductif et généralisation

> Préférer la règle qui lit le moins de bits est un biais inductif. Cette préférence conduit ici à lire le dernier bit. Les deux exemples ne garantissent pas que ce choix sera juste sur 010. Pour juger la généralisation, il faut confronter la règle à des cas nouveaux et représentatifs.

Combien de règles reproduisent exactement les observations ? Cela dépend des données et des règles autorisées. Si l’on impose de lire un seul bit, seul le dernier distingue 000 de 001. Si la sonde associe à 010 tantôt 0, tantôt 1, aucune règle déterministe fondée sur ces trois bits ne peut reproduire les deux réponses.

## Ce que l’ordre laisse indécis

Les deux équipes classent les mots dans le même ordre. Si neuf cas sur dix du groupe supérieur sont positifs, la fréquence observée vaut 0,9. Avec six, elle vaut 0,6. Pour juger la calibration, il faut examiner chaque groupe sur de nouvelles observations et tenir compte des effectifs, comme page 214.

## Un bit de plus

Les seize mots forment huit paires. Deux sont fixées, six restent libres. On compte donc 2 puissance 6, soit 64 règles. Compléter les quatre bits transforme un nombre k de 1 en 4 - k. La parité ne change plus. Cette règle donne alors la même classe à deux mots qui doivent recevoir des classes opposées.
