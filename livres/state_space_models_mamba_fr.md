# Des systèmes dynamiques à S4 et Mamba

[Notebook associé](tp_state_space_models_mamba_fr.ipynb)

## Prédire avant de calculer
Un état h résume le passé d'un signal x. Pour un système linéaire invariant dans le temps,
$$\dot h=Ah+Bx,\quad y=Ch+Dx.$$
Avec un pas Δ et une entrée constante sur chaque intervalle, la discrétisation exacte donne
$$\bar A=e^{\Delta A},\quad \bar B=\int_0^\Delta e^{sA}B\,ds,\quad h_k=\bar A h_{k-1}+\bar B x_k.$$
Si A est inversible, l'intégrale vaut A^{-1}(e^{ΔA}-I)B. Un mode a+iω produit une oscillation amortie si a<0. La stabilité asymptotique du système continu exige que toutes les valeurs propres aient une partie réelle strictement négative.

## Mémoire et convolution
Avec état initial nul, la sortie est une convolution causale dont les coefficients sont C A_bar^j B_bar, auxquels s'ajoute le terme direct D. Une récurrence peut donc être calculée sans matrice d'attention dense. S4 exploite une structure particulière de l'opérateur d'état ; Mamba rend notamment B, C et Δ dépendants de l'entrée et utilise un scan sélectif. La convolution fixe ne s'applique plus en général. Le coût linéaire en longueur ne signifie pas une mémoire parfaite ni une vitesse garantie.

## Expérience
Comparer une récurrence et sa convolution, puis faire varier la constante de temps. Le notebook illustre un SSM linéaire, pas une implémentation de Mamba.

[Article S4](https://arxiv.org/abs/2111.00396) · [Mamba](https://arxiv.org/abs/2312.00752)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
