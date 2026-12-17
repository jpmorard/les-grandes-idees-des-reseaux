# Une image plus fidèle, un chiffre faux ?

Dans un atelier FIDLE, un réseau apprend à la fois à débruiter une image et à reconnaître un chiffre. Pour séparer ces deux objectifs, reprenons l’afficheur à sept segments de la page 235. Le chiffre de départ est un 8. Ses sept barres ont toutes une intensité de 1.

## 1   Deux façons de reconstruire le même chiffre

Un premier débruiteur, A, restitue six barres à 1 et celle du milieu à 0,49. Un second, B, restitue toutes les barres à 0,75. La reconstruction est évaluée en faisant la moyenne des sept écarts au carré par rapport aux intensités d’origine.

![Un 8 de référence, un 8 dont la barre centrale est atténuée et un 8 dont les sept barres sont uniformément atténuées.](debruitage_du_huit_et_erreur_de_lecture_fr.svg)

Sans arrondir les intensités, calculez les deux erreurs de reconstruction. Quel débruiteur choisiriez-vous si vous vouliez seulement refaire l’image ?

## 2   Lisez le chiffre

Un lecteur considère qu’une barre est allumée dès que son intensité atteint 0,50. Il lit le chiffre formé par les barres allumées. Quels chiffres lit-il après A et après B ? Que change un seuil de 0,45 ?

> Un seul segment peut décider du chiffre. Quel poids ce segment reçoit-il dans la moyenne des sept erreurs ?

## 3   Faites un choix explicite

Pour chaque sortie, ajoutez à son erreur de reconstruction une pénalité de poids positif si la lecture est fausse. À partir de quel poids les deux sorties échangent-elles leur classement au seuil de 0,50 ?

D’après le cours FIDLE sur les autoencodeurs et l’atelier K3AE4. Les intensités, le lecteur à seuil et le critère commun sont construits pour ce défi.

[FIDLE · Autoencodeurs](https://fidle.cnrs.fr/w3/archives/2024-2025/08-AE-VAE.html) · [Vidéo du cours](https://www.youtube.com/watch?v=iuVcXhIhnrk) · [Atelier K3AE4](https://fidle.cnrs.fr/done/04-ExtAE-with-MNIST==K3AE4.done==.html)

# Ce que le débruitage peut effacer

## Comparer les erreurs de reconstruction

Pour A, six termes sont nuls. Seule la barre du milieu s’écarte de sa cible, de 0,51. Pour B, chacune des sept barres s’écarte de 0,25. La moyenne de sept carrés identiques vaut l’un de ces carrés.

$$E_A=\frac{(1-0{,}49)^2}{7}\simeq 0{,}03716\qquad E_B=(1-0{,}75)^2=0{,}0625$$

Le débruiteur A gagne sur ce critère. La barre du milieu porte un septième du poids total, comme chacune des autres.

## Comparer les lectures

Avec un seuil de 0,50, la barre centrale de A s’éteint. Il reste les six barres du contour, qui forment un 0. Le lecteur de B voit encore un 8. Avec un seuil de 0,45, les deux sorties sont lues comme un 8. Aucun pixel de la reconstruction n’a changé.

## Donner un prix à la mauvaise lecture

Notons c le prix d’une erreur de lecture. L’indicatrice vaut 1 quand le chiffre lu est faux et 0 sinon. Pour ce seul exemple, au seuil de 0,50, les deux coûts sont

$$J=E+c\,\mathbf{1}_{\mathrm{erreur}}\qquad J_A=E_A+c\qquad J_B=E_B.$$

Les deux coûts coïncident pour un prix égal à la différence des erreurs de reconstruction. On obtient environ 0,02534. En dessous, A gagne. Au-dessus, B gagne. Au seuil de 0,45, les deux lectures sont justes et A garde l’avantage pour tout prix positif.

## Passer du dessin au réseau

Un autoencodeur apprend à encoder son entrée puis à la reconstruire. Dans l’atelier FIDLE, une autre sortie apprend à classer. Le réseau peut donc exploiter des indices qui ne sont plus visibles sur l’image reconstruite. Notre lecteur à seuil rend la perte d’une barre facile à suivre.

> Ce seul 8 ne permet pas de choisir le seuil. Testez aussi des 0 dont la barre centrale reçoit du bruit. Fixez le prix des confusions et le seuil avant le test final.
