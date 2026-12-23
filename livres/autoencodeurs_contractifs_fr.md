# Autoencodeurs contractifs : apprendre une représentation stable

[Notebook associé](tp_autoencodeurs_contractifs_fr.ipynb)

## Prédire avant de calculer
Un encodeur f et un décodeur g minimisent une erreur de reconstruction. Un autoencodeur contractif ajoute une pénalité sur la jacobienne de l'encodeur :
$$L(x)=\|x-g(f(x))\|^2+\lambda\|J_f(x)\|_F^2.$$
La norme de Frobenius est la somme des carrés de toutes les sensibilités, sous la racine. Sa pénalisation réduit localement la sensibilité moyenne aux perturbations isotropes. Elle ne garantit pas une robustesse globale ; une pénalité excessive peut écraser les représentations.

## Calcul
Pour f(x)=tanh(Wx+b), J=diag(1-f(x)^2)W. La norme au carré est donc la somme, sur les unités, de (1-f_i²)² fois la norme au carré de la ligne i de W. Pour un encodeur général, une estimation stochastique via produits jacobienne-vecteur peut éviter la matrice dense : E||Jv||²=||J||_F² si E[vv^T]=I.

Comparer reconstruction et sensibilité à λ variable sur un jeu indépendant. En détection d'anomalies, calibrer les seuils séparément ; une faible erreur de reconstruction n'est pas une preuve de normalité.

[Jacobienne](jacobienne_hessienne_et_retropropagation_fr.md) · [Article fondateur](https://proceedings.mlr.press/v15/rifai11a.html)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
