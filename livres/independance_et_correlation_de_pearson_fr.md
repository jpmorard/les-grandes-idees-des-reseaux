# Indépendance et corrélation de Pearson

**Dépendance.** La distribution de Y sachant X varie avec la valeur de X. En cas d’indépendance, elle reste la même.

**Corrélation de Pearson.** Elle mesure la tendance linéaire entre X et Y. Elle peut valoir zéro alors que X renseigne sur Y.

Le coefficient est défini si les deux écarts-types sont finis et strictement positifs.

$
\rho(X,Y) = \frac{\mathrm{Cov}(X,Y)}{\sigma_X\,\sigma_Y}
$

Si X et Y sont indépendantes, E[XY] = E[X] E[Y]. La covariance et la corrélation de Pearson sont alors nulles.

## Un exemple de dépendance avec une corrélation nulle

Si X est uniforme sur [−1, 1] et Y = X², X détermine exactement Y. Les variables sont donc dépendantes. Par symétrie, E[X] = E[X³] = 0. Comme XY = X³, la covariance et la corrélation valent zéro.

![Pour X = 1/2, cinq valeurs de Y restent possibles à gauche, avec une probabilité de 1/5 chacune. À droite, la parabole Y = X² donne exactement Y = 1/4. La corrélation vaut zéro dans les deux cas.](independance_et_correlation_de_pearson_fr.svg)

## À retenir

- **Indépendance** → connaître X n’apporte aucune information sur Y.
- **Corrélation de Pearson nulle** → aucune tendance linéaire globale.
