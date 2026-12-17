# Un relais peut-il réparer un message ?

Une consigne traverse plusieurs relais. Elle arrive fidèle au premier relais dans 96 % des cas. À chaque étape, une consigne fidèle le reste avec une probabilité de 0,94. Une consigne déformée redevient fidèle avec une probabilité de 0,35.

## 1   Suivez les deux chemins

Sur 10 000 transmissions, combien de consignes attendez-vous dans chacune des quatre cases d’arrivée ? Par quels chemins la consigne peut-elle être fidèle au deuxième relais ?

![Sur 10 000 consignes, 9 600 arrivent fidèles et 400 déformées au premier relais. Les deux branches colorées mènent à une consigne fidèle au deuxième.](deux_chemins_vers_un_message_fidele_fr.svg)

Une consigne tirée au hasard est fidèle au deuxième relais. Quelle est la probabilité qu’elle l’ait déjà été au premier ? Quel total faut-il placer au dénominateur ?

## 2   Et après cent relais ?

Notons p la probabilité d’être fidèle avant une étape. Exprimez la probabilité après cette étape en fonction de p. Cherchez une valeur de p qui reste inchangée. De quel côté de cette valeur le relais améliore-t-il la fidélité ?

> Une équipe affirme que la fidélité finit par tomber à zéro, car chaque relais risque de déformer le message. Quel chemin a-t-elle oublié ?

## 3   Des relais à la reformulation automatique

Un outil réécrit une fiche technique. Une seconde version peut corriger une erreur ou en introduire une. Si la première version est fidèle dans 70 % des cas, que donnerait une nouvelle réécriture selon ce modèle ? Et si elle l’est dans 96 % des cas ?

D’après le baccalauréat, spécialité mathématiques, Antilles-Guyane, juin 2026, jour 2, exercice 1. L’application à la réécriture est une hypothèse à tester.

# Quand la correction compense les erreurs

## Choisir le bon dénominateur

Parmi les 9 600 consignes fidèles, on en attend 9 024 qui le restent et 576 qui se déforment. Parmi les 400 autres, 140 sont corrigées et 260 restent déformées. Les effectifs attendus totalisent bien 10 000.

Pour calculer la probabilité de finir fidèle, on compte les deux chemins. Pour remonter au premier relais, on se limite ensuite aux 9 164 consignes fidèles à l’arrivée. Notons F le fait d’être fidèle et précisons le relais en indice.

$$P(F_2)=\frac{9\,024+140}{10\,000}=0{,}9164\qquad P(F_1\mid F_2)=\frac{9\,024}{9\,164}\simeq 0{,}9847$$

## Repérer le point d’équilibre

Appelons p la probabilité de fidélité et indiquons le numéro du relais en indice. À chaque étape, le premier terme compte ce qui reste fidèle et le second ce qui est réparé.

$$p_{n+1}=0{,}94p_n+0{,}35(1-p_n)=0{,}35+0{,}59p_n$$

À l’équilibre, la même valeur q figure des deux côtés. Ainsi 0,41 fois q vaut 0,35. On obtient q = 35/41, soit environ 85,37 %. Soustrayons l’égalité vérifiée par q de celle vérifiée par les probabilités successives.

$$p_{n+1}-q=0{,}59(p_n-q)\qquad p_n=q+(0{,}59)^{n-1}(p_1-q)$$

L’écart garde son signe et perd 41 % de sa valeur à chaque étape. Il tend vers zéro. Au centième relais, la probabilité vaut déjà 85,37 % à deux décimales près. En partant de 70 %, on passe à 76,3 %. En partant de 96 %, on descend à 91,64 %.

## La question à poser avant de réécrire

Si l’on exige une consigne fidèle à chaque étape et si la transition ne dépend que de l’état présent, la probabilité vaut 0,96 multiplié par 0,94 à la puissance n - 1. Elle tend bien vers zéro. La fidélité finale autorise des réparations.

> Les deux taux du bac sont fictifs pour un outil de rédaction. Sur des fiches relues indépendamment, mesurez séparément les erreurs introduites et les erreurs corrigées. Vérifiez que ces taux restent stables d’une étape à la suivante.
