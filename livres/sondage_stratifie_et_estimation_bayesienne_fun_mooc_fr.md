# Qui faut-il mesurer davantage ?

Un service traite 80 % des requêtes la nuit et 20 % en pointe. Le contrat porte sur le délai moyen d’une requête. Chaque période forme une strate, c’est-à-dire un groupe dans lequel on peut tirer des requêtes au hasard.

## 1   Deux groupes, deux décisions

Une sonde prend dix mesures de nuit et dix en pointe. Elle observe des moyennes respectives de 10 et 40 millisecondes. Quelle réponse donne la moyenne brute des vingt observations ? Que vaut l’estimation qui respecte la composition du trafic ?

![La nuit représente quatre cinquièmes des requêtes mais la moitié des mesures. Les écarts-types sont de 2 et 8 millisecondes.](sondage_deux_strates_une_seule_population_fr.svg)

## 2   Préparez la prochaine collecte

On dispose de vingt nouvelles mesures, au même coût. Les écarts-types des délais dans les deux groupes sont supposés connus et valent 2 et 8 ms. Les tirages sont indépendants, avec remise. Faut-il copier les proportions du trafic et faire seize mesures de nuit, ou garder dix mesures dans chaque groupe ?

> Distinguez le poids d’un groupe dans la réponse du nombre de mesures nécessaires pour connaître sa moyenne.

## 3   Et si la proportion de pointe était inconnue ?

Sur dix requêtes tirées cette fois dans tout le trafic, deux sont en pointe. Avant de les voir, on donnait la même densité à toutes les proportions entre 0 et 1. Trouvez la moyenne de la proportion après observation. Utilisez le calcul du corrigé pour vérifier votre intuition.

Inspiré de deux cours de FUN-MOOC sur les sondages et l’estimation bayésienne. Les délais et la collecte sont fictifs.

# Mesurer plus là où les délais varient

## Choisir la grandeur à estimer

La moyenne brute donne autant de poids aux deux groupes. Elle vaut 25 ms. La nuit représente pourtant quatre requêtes sur cinq. Avec les proportions du service, on obtient 0,8 fois 10 plus 0,2 fois 40, soit 16 ms. Cette correction suppose un tirage représentatif au sein de chaque groupe.

## Calculer l’effet du partage

Notons n le nombre de mesures de nuit. Une moyenne de n mesures indépendantes de même loi a pour variance la variance individuelle divisée par n. Comme les deux moyennes sont indépendantes, les variances s’additionnent après multiplication par les carrés des poids.

$$V(n)=\frac{(0{,}8\times 2)^2}{n}+\frac{(0{,}2\times 8)^2}{20-n}=\frac{51{,}2}{n(20-n)}$$

La variance vaut 0,8 pour seize mesures de nuit et 0,512 pour dix, en millisecondes carrées. Pour trouver le minimum, cherchons le plus grand dénominateur possible.

$$n(20-n)=100-(n-10)^2$$

Le maximum est atteint pour dix mesures de nuit. La dispersion en pointe compense ici exactement le plus faible poids de cette strate. Avec deux écarts-types égaux, ce partage ne serait plus optimal.

## Apprendre le poids d’une strate

Notons p la proportion inconnue et X le nombre de requêtes en pointe. Supposons dix tirages indépendants dans tout le trafic. La vraisemblance d’observer deux requêtes en pointe est proportionnelle au produit suivant. Avec une densité initiale uniforme, la densité après observation lui est aussi proportionnelle.

$$p^2(1-p)^8\qquad E[p\mid X=2]=\frac{\int_0^1p^3(1-p)^8\,dp}{\int_0^1p^2(1-p)^8\,dp}=\frac{3}{12}$$

Le notebook vérifie le rapport en développant les puissances. Si on tient les deux moyennes pour connues, la moyenne bayésienne du délai vaut alors 17,5 ms.

> Les dix requêtes tirées sans imposer leur groupe renseignent sur sa fréquence. Les dix mesures imposées dans chaque groupe n’apportent pas cette information.
