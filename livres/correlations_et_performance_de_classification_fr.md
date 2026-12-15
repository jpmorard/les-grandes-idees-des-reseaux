# Mêmes corrélations, 32,63 points d’écart

La page 69 montre qu’une corrélation nulle peut cacher une dépendance. Si l’on connaît toutes les corrélations deux à deux, peut-on prévoir la proportion de réponses justes d’un classifieur ?

Dans cinq jeux synthétiques, deux mesures servent à prédire une classe Y, codée 0 ou 1. Sur chaque échantillon d’apprentissage, la corrélation de Pearson entre les mesures vaut 0,20 et chacune a une corrélation de 0,30 avec Y, à l’arrondi numérique près.

| Bonnes réponses au test | Réseau de neurones | Régression logistique |
| --- | ---: | ---: |
| Gaussienne | 66,33 % | 66,62 % |
| Ou exclusif (XOR) | 98,96 % | 63,29 % |
| Anneaux concentriques | 95,28 % | 61,92 % |
| Amas | 88,47 % | 53,62 % |
| Queues épaisses | 72,01 % | 69,47 % |

Le réseau possède deux couches cachées de 32 neurones chacune. Pour chaque géométrie, cinq tirages de 4 000 exemples d’apprentissage et de 20 000 exemples de test, avec cinq initialisations par tirage, donnent au total 125 réseaux.

## Que mesure l’écart ?

À modèle fixé, le réseau passe de 66,33 % à 98,96 %, soit 32,63 points. À données fixées, sur le XOR, il dépasse la régression logistique de 35,67 points. Dans le XOR classique, les points d’une même classe occupent deux coins opposés d’un carré. Aucune droite ne sépare les deux classes.

Dans le cas gaussien, les classes se recouvrent. Même la meilleure règle possible atteint environ 66,28 % en moyenne. Sur un échantillon fini, le score observé peut dépasser légèrement cette valeur.

## Ce que la matrice ne dit pas

Pour une mesure x donnée, la règle de Bayes choisit la classe la plus probable. Si P(Y = 1 | X = x) vaut 0,60, elle choisit 1 et se trompe dans 40 % des cas à cet endroit. La moyenne de ces erreurs minimales sur les valeurs de X est le risque de Bayes. Une même matrice de corrélation peut donc correspondre à des probabilités conditionnelles et à des risques optimaux différents.

Lorsque les distributions diffèrent, la similarité moyenne des représentations internes, mesurée par alignement de noyaux centrés (CKA), passe de 0,916 dans la première couche à 0,562 dans la seconde. La seconde couche paraît plus sensible à la géométrie des données.

Pour prévoir une congestion, tracez le débit et le délai de chaque observation en distinguant les classes par couleur. Comparez ensuite une règle linéaire et un modèle non linéaire sur les mêmes périodes de test. Les 32,63 points de cette expérience en deux dimensions ne prédisent pas le gain sur votre réseau.

Les [résultats par distribution](https://github.com/Emmimal/correlation-blind/blob/main/results/tables/summary_by_dataset.csv) et le [protocole de l’expérience](https://github.com/Emmimal/correlation-blind) permettent de vérifier le calcul. Soustrayez les deux premières valeurs de la colonne `mlp_acc` dans le sens XOR moins gaussienne et multipliez par 100. On obtient 32,6324 points, soit 32,63 après arrondi.

**À vous de comparer.** La régression logistique passe de 66,62 % à 63,29 %. Son taux recule donc de 3,33 points. Quelle propriété de la frontière de décision pourrait expliquer ce changement de sens ? Relisez les pages 69, 73 et 96, puis comparez les nuages de points à la page 88.
