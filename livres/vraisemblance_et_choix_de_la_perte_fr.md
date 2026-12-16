# Prédire un délai ou annoncer une alerte ?

À charge croissante, on mesure 11, 16 et 15 millisecondes (ms). Ces trois relevés fictifs vont servir deux fois. Pour organiser une file, on voudrait prévoir la durée. Pour avertir un opérateur, on voudrait la probabilité de dépasser 14 ms. Que reste-t-il des mesures dans chaque cas ?

![Les trois délais et la ligne de seuil à 14 ms deviennent trois réponses binaires, zéro, un, un.](delai_ou_alerte_fr.svg)

## Ce que l’on décide de conserver

Notons x la charge en dizaines de points de pourcentage. Elle vaut successivement 1, 2 et 3. La durée y reste un nombre en ms. L’indicateur t vaut 1 si y dépasse 14 ms et 0 sinon. Deux durées différentes peuvent ainsi donner la même étiquette.

> Si le dernier délai passe à 25 ms, quelles données changent pour chaque modèle ?

**Corrigé.** La durée augmente de 10 ms. La dernière étiquette reste égale à 1. Une droite ajustée aux durées peut changer alors que le jeu de données binaires reste identique.

## Du modèle à la règle de calcul

Une vraisemblance L mesure la compatibilité des observations avec un réglage. Comme le logarithme est croissant, maximiser L revient, pour L positive, à minimiser son logarithme négatif.

$$\underset{\theta}{\mathrm{arg\,max}}\ L(\theta) = \underset{\theta}{\mathrm{arg\,min}}\ [-\ln L(\theta)]$$

Gardons cette règle. Les deux prochaines pages changent uniquement ce que le modèle cherche à prévoir et la loi associée.

# Pourquoi mettre les résidus au carré ?

Une sonde ajoute une erreur à chaque délai prévu. Pour comprendre la régression de la page 171, supposons les erreurs indépendantes à charges fixées, de loi normale, centrées, de même écart-type connu s strictement positif. Les délais sont exprimés en ms.

## Écrire la densité d’une mesure

La droite de paramètres a et b prévoit ax + b. Le résidu r est la différence entre la mesure et cette prévision. Pour une observation, la loi normale donne la densité suivante, évaluée au délai mesuré.

$$r_i=y_i-(a x_i+b),\qquad f_i=\frac{1}{s\sqrt{2\pi}}\exp\left(-\frac{r_i^2}{2s^2}\right)$$

Pour une variable continue, une densité décrit la répartition des valeurs au voisinage d’un point. Une probabilité sur un intervalle s’obtient en intégrant cette densité.

## Démontrer l’équivalence

L’indépendance conditionnelle donne un produit des n densités. Le logarithme transforme ce produit en somme. Son signe moins rend les carrés positifs.

$$L=\prod_{i=1}^{n} f_i,\qquad -\ln L=n\ln(s\sqrt{2\pi})+\frac{1}{2s^2}\sum_{i=1}^{n}r_i^2$$

Le premier terme ne dépend ni de a ni de b. Dans le second, le facteur devant la somme est positif et fixe. Les deux critères classent donc les droites dans le même ordre.

## Si la précision change

Une première sonde a un écart-type de 1 ms et une seconde de 2 ms. À résidus égaux, laquelle pèse le plus sur le choix de la droite ?

**Corrigé.** Chaque carré est divisé par deux fois sa variance. Le premier pèse quatre fois plus que le second. On retrouve les poids de la page 184. La normalité justifie ici les moindres carrés par la vraisemblance. On peut aussi choisir ce critère pour son coût pratique.

# Pourquoi prendre le logarithme d’une probabilité ?

Reprenons les alertes 0, 1, 1. Pour chaque charge, le modèle annonce une probabilité p strictement comprise entre 0 et 1. Une variable de Bernoulli vaut 1 avec probabilité p et 0 avec probabilité 1 - p.

## Une seule écriture pour les deux issues

$$P(T_i=t_i\mid x_i)=p_i^{t_i}(1-p_i)^{1-t_i}$$

Si t vaut 1, le second facteur vaut 1. Si t vaut 0, c’est le premier. En supposant les alertes indépendantes à charges fixées, multiplions ces probabilités. Puis prenons le logarithme négatif et divisons par n.

$$-\frac{1}{n}\ln L=-\frac{1}{n}\sum_{i=1}^n[t_i\ln p_i+(1-t_i)\ln(1-p_i)]$$

C’est l’entropie croisée binaire moyenne. Avec le logarithme naturel, elle se mesure en nats. Divisez par ln 2 pour retrouver les bits de la page 67. Ce facteur positif laisse inchangé le réglage optimal.

## Où intervient la régression logistique ?

On peut choisir un score z = ax + b puis le transformer en probabilité avec la fonction sigmoïde. Pour une observation, la perte devient une fonction de z.

$$p=\frac{1}{1+e^{-z}},\qquad \ell(z)=\ln(1+e^z)-tz,\qquad \ell'(z)=p-t$$

Pour vérifier l’égalité, écrivez p sous la forme exp(z) / (1 + exp(z)) et remplacez les deux logarithmes. Quelle valeur prédit le meilleur modèle constant pour nos trois alertes ?

**Corrigé.** Pour un même score b, la dérivée moyenne vaut p - 2/3. La sigmoïde croît strictement. La dérivée passe du négatif au positif quand p franchit 2/3, soit b = ln 2. Avec uniquement des alertes, le meilleur score tendrait vers l’infini.

# La droite est une projection

Retrouvons la meilleure droite pour les délais 11, 16 et 15 ms. Imaginez un point de l’espace à trois coordonnées pour chaque triplet de prévisions. Toutes les droites possibles donnent des points du plan engendré par les vecteurs x et u.

$$x=(1,2,3),\quad u=(1,1,1),\quad \widehat y=ax+bu$$

## Une preuve sans dériver

Essayez a = 2 et b = 10. Les prévisions valent 12, 14 et 16. Le résidu r vaut donc (-1, 2, -1). Son produit scalaire avec u est nul. Celui avec x vaut -1 + 4 - 3 = 0. Le résidu est ainsi perpendiculaire au plan entier.

Une autre droite déplace les prévisions d’un vecteur h de ce plan. En développant le carré de la distance, le terme croisé disparaît.

$$\|r-h\|^2=\|r\|^2-2\,r^\top h+\|h\|^2=6+\|h\|^2$$

Le minimum vaut 6 ms², atteint uniquement pour h nul. Comme x et u sont indépendants, il existe un seul couple de coefficients donnant ces prévisions.

## Retrouver la formule de l’article

Écrivons X pour la matrice dont les colonnes sont x et u, puis w pour la colonne des coefficients a et b. Les deux conditions d’orthogonalité donnent les équations normales.

$$X^\top(y-Xw)=0\quad\Longleftrightarrow\quad X^\top Xw=X^\top y$$

> Que devient l’unicité si toutes les charges valent 2 ?

**Corrigé.** Seul le nombre 2a + b est observable. La meilleure constante est la moyenne 14. Les couples (2, 10) et (0, 14) conviennent tous deux. Le prochain chapitre explique comment repérer cette difficulté avant le calcul.
