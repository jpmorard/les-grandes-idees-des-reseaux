# Qui a écrit ces douze chiffres ?

Avant de regarder la figure, inventez une suite de douze chiffres, des 0 et des 1, pour imiter douze lancers indépendants d’une pièce équilibrée. Pliez la feuille. Votre partenaire lance une pièce douze fois et note 0 pour pile et 1 pour face.

## 1   Deux suites à départager

Les deux exemples ci-dessous ont chacun six 0 et six 1. Que remarquez-vous si vous les lisez de gauche à droite ? Appelez alternance tout passage de 0 à 1 ou de 1 à 0. Un trait relie deux chiffres différents.

![Dans A, chaque paire voisine change. Dans B, les chiffres se répètent par groupes de trois.](compter_les_alternances_de_deux_suites_binaires_fr.svg)

Comptez les alternances de A, de B puis des deux suites de votre binôme. Un élève propose de classer une suite comme inventée dès qu’elle présente au moins dix alternances. Quelle décision prend-il pour A et B ? Une pièce pourrait-elle produire A ?

## 2   Une règle à mettre à l’épreuve

Sur une suite de douze lancers, combien de fois peut-on changer de chiffre ? Pour construire une suite, choisissez le premier chiffre, puis indiquez à chaque pas si le chiffre change ou se répète. Combien de suites présentent exactement onze alternances ? Et exactement dix ?

Quel est alors le risque de classer comme inventée une suite produite par une pièce ? Parmi toutes les suites signalées, quelle proportion a été inventée ? La première réponse suffit-elle pour le savoir ?

## 3   Préparer la soutenance

Dans votre carnet de bord, notez votre prévision, le seuil choisi et ce qui vous ferait changer d’avis. Gardez les essais, même ceux qui vous surprennent. À deux, préparez un dessin et un calcul à présenter en trois minutes.

> Les deux exemples illustrent le critère. Leur origine ne vous a pas été donnée.

# Que vaut un soupçon ?

## Compter les suites signalées

Il y a onze intervalles entre douze chiffres. A change onze fois et B trois fois. Seule A déclenche le signal. B suit pourtant un motif très régulier. Notre règle ne repère donc qu’une forme particulière de régularité.

Avec onze changements, le premier chiffre impose toute la suite. Il y a deux possibilités. Avec dix changements, choisissez le premier chiffre puis l’unique intervalle où il se répète. Vous obtenez deux fois onze suites. Chacune se reconstruit d’une seule façon.

$$2+2\times 11=24\qquad 2^{12}=4\,096$$

## Dans quel sens lit-on la probabilité ?

Si la pièce est équilibrée et les lancers indépendants, les 4 096 suites ont la même probabilité. On ne leur impose pas de contenir six 1. La règle signale à tort 24 suites, soit environ 0,586 % des tirages de douze chiffres.

$$P(\mathrm{signal}\mid\mathrm{tirage})=\frac{24}{4\,096}$$

Peut-on en conclure que plus de 99 % des suites signalées sont inventées ? Imaginez une boîte remplie uniquement de suites tirées à pile ou face. Tous les signaux y seraient faux. Pour inverser la condition, il faut aussi connaître la part des suites inventées et la fréquence du signal parmi elles.

## Tester devant la classe

Fixez le seuil avant le test. Recueillez de nouvelles suites auprès d’autres binômes qui ignorent la règle. Mélangez les feuilles et cachez leur origine jusqu’au classement. Gardez toutes les productions d’une même personne dans le même lot.

À l’oral, l’un explique le calcul. L’autre dévoile les résultats et donne deux fractions. Parmi les suites de la pièce, combien sont signalées ? Parmi les suites inventées, combien sont repérées ? Si vous modifiez le seuil, réservez de nouveaux binômes pour le prochain test.

Dans le notebook, gardez seulement les suites qui ont six 1, comme A et B. Le signal apparaît alors 12 fois sur 924. Pourquoi le choix de l’échantillon a-t-il modifié le taux de fausses alertes ?

> Cette enquête s’inspire de « Fabriquer du hasard », un travail personnel encadré (TPE) du lycée Nevers de Montpellier. La préparation en binôme reprend une idée d’Éduscol.
