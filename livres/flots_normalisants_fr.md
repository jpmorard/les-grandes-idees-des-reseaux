# De la jacobienne aux modèles génératifs

[Prérequis : jacobienne et rétropropagation](jacobienne_hessienne_et_retropropagation_fr.md) · [Vraisemblance](vraisemblance_et_choix_de_la_perte_fr.md) · [TP Python](tp_flots_normalisants_fr.ipynb)

## Prédire avant de calculer

Une transformation double une longueur. Que devient la densité de probabilité si la masse reste constante ? Pour Z gaussienne standard et X = 2Z, la variance devient 4 et la densité au point 2z est divisée par deux.

En dimension deux, prenons F(u,v) = (3u+v,2v). Le carré unité devient un parallélogramme d'aire 6.

![Transformation du carré unité](jacobienne_transformation_volume_fr.svg)

$$J_F=\begin{pmatrix}3&1\\0&2\end{pmatrix},\qquad \det J_F=6.$$

Une densité de 0,12 au point initial devient 0,02 au point correspondant. Il s'agit de densités, non de probabilités ponctuelles.

## Conserver la masse

Pour un difféomorphisme f entre ouverts de même dimension, avec X=f(Z), le changement de variable donne

$$p_X(f(z))=\frac{p_Z(z)}{|\det J_f(z)|}.$$

En effet, l'intégrale de la densité sur une région transformée doit égaler la probabilité de la région initiale. Le déterminant absolu mesure le facteur local de volume. Une jacobienne non singulière garantit seulement une inversion locale, pas une inversion globale.

## Composer les transformations

Un flot normalisant compose des transformations inversibles f_k, avec z_k=f_k(z_{k-1}) et une densité initiale simple, par exemple une gaussienne.

$$\log p_X(x)=\log p_Z(z_0)-\sum_{k=1}^K\log|\det J_{f_k}(z_{k-1})|.$$

Pour évaluer une observation, on remonte les inverses. Pour générer une observation, on échantillonne la gaussienne puis on applique les transformations. On minimise la moyenne des log-vraisemblances négatives sur les données d'apprentissage.

## RealNVP : éviter le déterminant dense

Séparons z en deux blocs a et b.

$$x_a=z_a,\qquad x_b=z_b\odot\exp(s(z_a))+t(z_a).$$

Les fonctions s et t peuvent être des réseaux non inversibles. L'inverse du couplage est explicite :

$$z_a=x_a,\qquad z_b=(x_b-t(x_a))\odot\exp(-s(x_a)).$$

La jacobienne est triangulaire par blocs, avec I et diag(exp(s)) sur sa diagonale. Le log-déterminant est donc la somme des composantes de s. Son calcul est linéaire en dimension une fois s évalué, contrairement au déterminant dense générique de coût cubique. Alterner les blocs permet de transformer toutes les coordonnées.

## Expérimenter

Le notebook associé apprend une distribution Two Moons bruitée. Avant de lancer le calcul, prévoir ce qui arrive si les blocs ne sont jamais permutés. Vérifier l'inversion et l'annulation des log-déterminants aller-retour, puis comparer les vraisemblances sur un jeu indépendant. Le bruit rend la cible compatible avec une densité continue ; un flot bijectif ne transforme pas exactement une gaussienne en deux courbes sans épaisseur.

## Application aux réseaux

Apprendre la densité conjointe de mesures normales (latence, gigue, débit, SINR, pertes) permet de construire le score S(x)=-log p(x). Utiliser des fenêtres temporelles séparées pour apprentissage, calibration et test. Comparer à Mahalanobis, LOF et un autoencodeur avec les mêmes données et mesurer PR-AUC et taux de fausses alertes. Une forte vraisemblance ne garantit pas une observation normale ; tester explicitement les changements de régime. Les variables discrètes ou bornées exigent un modèle ou un prétraitement adapté, dont le changement de densité doit être pris en compte.

## Du flot discret au flot continu

Une équation différentielle dz/dt=v_theta(z,t) définit un flot sous des hypothèses d'existence et d'unicité. Le long d'une trajectoire,

$$\frac{d}{dt}\log p_t(z(t))=-\operatorname{div}v_\theta(z(t),t)=-\operatorname{Tr}(J_v).$$

L'intégration remplace la somme des log-déterminants. Le coût du solveur et les erreurs numériques doivent être mesurés.

Le Flow Matching apprend un champ de vitesse en régressant des vitesses cibles associées à des chemins probabilistes. Par exemple, pour une interpolation linéaire entre z et x, la cible conditionnelle est x-z. Le champ marginal appris transporte la distribution initiale vers la cible dans le cas idéal. Cette méthode ne requiert pas le calcul du déterminant pendant son entraînement. Elle est liée aux modèles de diffusion via certains chemins probabilistes, sans être identique à leur objectif de débruitage.

## Questions de contrôle

1. Si le déterminant absolu vaut 1/4, que devient la densité ? **Quatre fois plus grande au point correspondant.**
2. Pourquoi la transposée de J ne donne-t-elle pas le changement de densité ? **Elle sert notamment à remonter un gradient ; le facteur de volume est le déterminant absolu.**
3. Un score de vraisemblance suffit-il à prouver une panne réseau ? **Non : il faut une calibration et une validation indépendante.**

[Références scientifiques](flots_normalisants_sources_fr.md)
