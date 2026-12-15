# Le risque de Bayes, pas à pas

À chaque minute, on lit la charge d’un routeur. Peut-on prévoir une congestion pendant la minute suivante ? La seule information disponible, X, est la charge actuelle, faible ou forte. La cible Y vaut 1 en cas de congestion et 0 sinon.

Imaginons une population dont on connaît exactement les proportions. Le tableau les ramène à 1 000 minutes. Chaque erreur compte pour un point, qu’il s’agisse d’une fausse alerte ou d’une congestion manquée.

| Charge actuelle X | Congestion | Pas de congestion | Total |
| --- | ---: | ---: | ---: |
| Faible | 18 | 882 | 900 |
| Forte | 40 | 60 | 100 |
| Ensemble | 58 | 942 | 1 000 |

## Faut-il alerter quand la charge est forte ?

Cachez la dernière ligne. Parmi les 100 minutes à forte charge, une alerte systématique produit 60 erreurs. Garder le silence en produit 40. Même si la congestion est vingt fois plus probable à forte charge qu’à faible charge (40 % contre 2 %), elle reste minoritaire dans les deux groupes.

La règle de Bayes choisit la classe la plus probable dans chaque groupe. Ici, elle garde toujours le silence. Elle manque 18 + 40 = 58 congestions sur 1 000 minutes. Son risque vaut 5,8 %.

## Comment lire la formule générale ?

$$\mathcal R^* = 1 - \mathbb E_X[\max_y P(Y=y \mid X)]$$

Pour chaque valeur de X, le maximum porte sur les classes y. On retient la plus grande probabilité. C’est la chance de répondre juste. Le symbole E désigne la moyenne sur les valeurs de X, pondérée par leur fréquence. En retranchant cette moyenne de 1, on obtient le risque minimal R*.

Vérification : 1 − (0,90 × 0,98 + 0,10 × 0,60) = 0,058. Faire la moyenne simple des deux taux d’erreur donnerait 21 %. Ce calcul accorderait autant de poids aux 100 minutes à forte charge qu’aux 900 autres.

## Une nouvelle mesure peut-elle aider ?

Supposez que la longueur de la file permette de reconnaître exactement les 40 congestions à forte charge, sans rien changer à faible charge. Quel risque reste-t-il ?

Corrigé. Il reste 18 erreurs sur 1 000, soit 1,8 %. La limite dépend de l’information disponible. Dans une étude réelle, les fréquences observées ne donnent qu’une estimation des probabilités.

# 94,2 % de réussite et aucune alerte

Le classifieur de la page 73 donne 942 bonnes réponses sur 1 000. Pourtant, il laisse passer les 58 congestions. Prenons-le comme référence et essayons une autre règle : déclencher une alerte chaque fois que la charge est forte.

## Lire une matrice de confusion

| Décision | Congestion | Pas de congestion | Total |
| --- | ---: | ---: | ---: |
| Alerte | 40 | 60 | 100 |
| Silence | 18 | 882 | 900 |
| Ensemble | 58 | 942 | 1 000 |

Précision. Parmi les alertes, combien sont justifiées ? Lisez la première ligne : 40 sur 100, soit 40 %. Les 60 autres sont des faux positifs.

Rappel. Parmi les congestions, combien sont détectées ? Lisez la première colonne de nombres : 40 sur 58, soit environ 69 %. Les 18 congestions manquées sont des faux négatifs.

Exactitude. La diagonale compte les décisions correctes : (40 + 882) / 1 000 = 92,2 %. On perd deux points d’exactitude et on repère 40 congestions de plus.

## Que coûte une erreur ?

Exercice. Une fausse alerte coûte une unité et une congestion manquée en coûte cinq. Une décision correcte ne coûte rien. Quelle règle choisir ?

**Silence : 58 × 5 = 290 unités.     Alerte à forte charge : 60 + 18 × 5 = 150.**

Corrigé. La seconde règle économise 140 unités. Si p est la probabilité de congestion, alerter coûte en moyenne 1 − p et se taire coûte 5p. On alerte si 1 − p < 5p, donc si p > 1/6, soit environ 16,7 %. Seule la forte charge dépasse ce seuil. Le coût choisi change la décision optimale.

## Passer du calcul à des mesures réelles

À 10 h, utiliser la charge moyenne entre 10 h et 10 h 01 pour prévoir la congestion de cette même minute donnerait accès au futur. Cette fuite de données fausserait l’évaluation.

Entraînez le modèle sur les premières semaines. Choisissez le seuil sur une période de validation ultérieure. Figez ces choix, puis comparez une seule fois les deux règles sur la période de test la plus récente, avec les mêmes coûts.

À pratiquer : le premier travail pratique d’apprentissage automatique de la collection, consacré à la classification d’une classe rare.

# Quel seuil choisir pour demain ?

Un modèle entraîné le mois dernier donne chaque minute un score de risque entre 0 et 100. Un score élevé indique un risque élevé, sans forcément représenter un pourcentage.

## 1. Choisir sans regarder la suite

Sur dix minutes de validation, voici les scores classés selon ce qui s’est produit la minute suivante. On alerte dès que le score atteint le seuil. Comme à la page 74, une fausse alerte coûte 1 et une congestion manquée coûte 5.

**Sans congestion : 10, 20, 35, 45, 55, 65, 75.     Avec congestion : 50, 70, 90.**

Comparez les seuils 40, 50 et 60. Comptez les fausses alertes et les congestions manquées. Notez votre choix avant de lire le corrigé.

| Seuil | Fausses alertes | Congestions ratées | Coût |
| --- | ---: | ---: | ---: |
| 40 | 4 | 0 | 4 |
| 50 | 3 | 0 | 3 |
| 60 | 2 | 1 | 7 |

On retient 50. Passer à 60 éviterait une fausse alerte, mais ferait manquer la congestion de score 50, pour un surcoût de 4 unités.

## 2. Garder la règle et changer de période

**Sans congestion : 10, 15, 20, 25, 30, 45, 70.     Avec congestion : 40, 65, 85.**

Quel est le coût sur ces dix nouvelles minutes ? Et si l’on avait gardé le silence ?

Corrigé. Au seuil de 50, le score 70 déclenche une fausse alerte et le score 40 correspond à une congestion manquée. Le coût vaut 1 + 5 = 6, contre 15 pour le silence. Le coût de validation était de 3. Dix observations suffisent pour refaire le calcul, mais pas pour conclure que le réseau a changé.

## 3. Résister à la tentation de corriger après coup

Le seuil de 40 aurait coûté 2 sur le test. Le choisir maintenant ferait de ce test une nouvelle validation. Pour évaluer honnêtement ce choix, il faudrait réserver une autre période encore inconnue.

Pour aller plus loin : Damien Lejosne, élève de l’ENS Rennes, notes personnelles d’apprentissage automatique sur les erreurs et la matrice de confusion. MathAData, programme de l’ENS et du Collège de France, associe exercices sur papier et travaux numériques. Les données de cet exercice sont fictives.

[Damien Lejosne](https://perso.eleves.ens-rennes.fr/people/damien.lejosne/courses/M1/ML/course.html)

[MathAData](https://mathadata.fr/)

[TP sur la classification rare](../machine_learning_labs/notebooks/tp_ml_classification_rare.ipynb)
