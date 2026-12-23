# LayerNorm et RMSNorm : contrôler les échelles

[Notebook associé](tp_normalisation_layernorm_rmsnorm_fr.ipynb)

## Prédire avant de calculer
LayerNorm normalise les composantes d'un même vecteur de caractéristiques, non les observations d'un batch :
$$y_i=\gamma_i(x_i-\mu)/\sqrt{\sigma^2+\epsilon}+\beta_i.$$
La variance utilise ici le diviseur d. RMSNorm ne soustrait pas la moyenne :
$$y_i=\gamma_i x_i/\sqrt{d^{-1}\sum_j x_j^2+\epsilon}.$$
Avant les paramètres affines, LayerNorm donne une moyenne nulle et une variance proche de 1 ; RMSNorm donne un RMS proche de 1, mais pas nécessairement une moyenne nulle. L'invariance à une translation commune vaut pour LayerNorm, pas RMSNorm. L'invariance à une mise à l'échelle positive n'est qu'approximative lorsque ε est non nul.

## Dans un Transformer
La position de la normalisation (pré ou post bloc résiduel) change le chemin du gradient. La normalisation ne garantit pas à elle seule la stabilité. Calculer les réductions en précision suffisante et tester les entrées constantes.

[LayerNorm](https://arxiv.org/abs/1607.06450) · [RMSNorm](https://arxiv.org/abs/1910.07467)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
