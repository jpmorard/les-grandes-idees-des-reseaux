# Une alerte sur combien mérite un examen ?

La composition de physique de 2023 se termine par une question de sélection. Parmi des millions de courbes de lumière, lesquelles pourraient révéler un effet de microlentille gravitationnelle ? Pour un événement simple et isolé, on cherche ici un pic à peu près symétrique suivi d’un retour au niveau initial.

## 1   Inventez un critère qui puisse échouer

Chaque courbe donne cinq mesures de luminosité à intervalles réguliers. Le niveau de repos vaut 1. Comparez les mesures juste avant et juste après le maximum. Proposez un seuil sur leur différence en valeur absolue.

![Courbe A de valeurs 1, 2, 4, 2, 1. Courbe B de valeurs 1, 1, 4, 3, 1. Les maxima ont la même hauteur.](courbes_de_lumiere_et_tri_par_symetrie_fr.svg)

Supposons que les deux mesures voisines du maximum aient chacune une incertitude-type de 0,2 et des erreurs indépendantes. Quelle est l’incertitude-type de leur différence ? Comment tester la sensibilité de la décision au bruit ?

## 2   Passez à un million de courbes

Une enquête fictive contient 100 événements recherchés sur un million de courbes. Un filtre en repère 90 %. Sur les autres courbes, il déclenche à tort une alerte dans 0,1 % des cas.

> Une personne qui ouvre une alerte a-t-elle neuf chances sur dix de trouver un vrai événement ? Calculez les nombres attendus avant de répondre.

Combien de fausses alertes peut-on accepter si l’on veut qu’au moins la moitié des alertes correspondent à de vrais événements, à rappel inchangé ?

Inspiré de la composition de physique de l’agrégation externe 2023, question 52. La simulation d’incertitude reprend la démarche des questions 27 à 31 sur une autre expérience. Les taux sont inventés pour le calcul.

# Compter aussi les courbes ordinaires

## Un filtre de présélection

La différence absolue entre les voisins du pic vaut 0 pour A et 2 pour B. Avec un seuil de 0,5, on retient A et on écarte B. Un autre phénomène peut produire une courbe symétrique. Chercher des répétitions et comparer les observations dans plusieurs bandes de couleur peut aider à écarter des candidats.

Pour la différence signée des deux lectures indépendantes, les variances s’ajoutent. Le signe négatif disparaît quand on élève le coefficient au carré.

$$u=\sqrt{0{,}2^2+0{,}2^2}\simeq 0{,}283$$

Pour essayer le filtre, fixez les courbes idéales et ajoutez aux deux lectures des erreurs gaussiennes indépendantes d’écart-type 0,2. Recommencez plusieurs milliers de fois. Comptez à quelle fréquence chaque courbe franchit le seuil. Cette expérience suppose que la position du pic est connue.

## Du rappel à la précision

Parmi les 100 événements, on attend 90 détections et 10 omissions. Parmi les 999 900 autres courbes, on attend 999,9 fausses alertes. Le nombre observé sera entier. L’espérance peut avoir une partie décimale.

$$P(\mathrm{cible}\mid\mathrm{alerte})=\frac{90}{90+999{,}9}\simeq 0{,}0826$$

Pour une courbe tirée au hasard parmi la population et signalée par le filtre, la probabilité recherchée est donc d’environ 8,26 %. Un bon rappel peut laisser aux spécialistes beaucoup de fausses alertes à examiner.

## Fixer une exigence mesurable

Pour atteindre une précision de 50 % avec 90 vraies alertes attendues, on doit avoir au plus 90 fausses alertes en moyenne. Le taux de déclenchement parmi les courbes ordinaires doit donc vérifier

$$f\leq\frac{90}{999\,900}\simeq 0{,}00009001.$$

Cela représente environ 0,009 % des courbes ordinaires. C’est une exigence sur le filtre. Rien ne garantit qu’un changement de seuil conserve le rappel.

> Le test de symétrie porte sur deux courbes idéales. Les taux du second calcul doivent être estimés séparément sur une population représentative du ciel observé.
