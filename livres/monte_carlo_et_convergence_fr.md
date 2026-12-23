# Du hasard à la connaissance : Monte-Carlo, convergence et coût du calcul

[Prérequis : statistiques par expérimentation](comprendre_les_statistiques_par_experimentation_fr.md) · [Prévoir, simuler et prouver](prevoir_simuler_et_prouver_un_calcul_de_probabilite_fr.md) · [TP](tp_monte_carlo_et_sobol_fr.ipynb)

## Prédire avant de calculer

Un disque unité occupe une aire π dans un carré d'aire 4. Tirons indépendamment N couples uniformes dans [-1,1]². L'indicatrice B_i vaut 1 si le point est dans le disque, 0 sinon.

![Disque et carré](monte_carlo_pi_fr.svg)

$$p=P(B_i=1)=\pi/4,\qquad \widehat\pi_N=\frac4N\sum_{i=1}^N B_i.$$

La loi des grands nombres assure la convergence presque sûre vers π. L'estimateur est sans biais et, par indépendance,

$$E[\widehat\pi_N]=\pi,\qquad \operatorname{Var}(\widehat\pi_N)=\frac{\pi(4-\pi)}{N}.$$

L'écart-type vaut environ 1,642/√N. Quadrupler N le divise par deux, sans garantir que chaque nouvelle estimation soit meilleure. Pour une sphère unité dans un cube de côté 2, le rapport des volumes vaut π/6 : remplacer 4 par 6 et tester x²+y²+z²≤1.

## Mesurer l'incertitude

Pour N grand, le théorème central limite donne un intervalle approximatif à 95 % : estimation ± 1,96 fois l'erreur standard estimée. Pour le disque, celle-ci vaut 4√(p_hat(1-p_hat)/N). Répéter l'expérience avec des graines indépendantes permet de vérifier empiriquement la dispersion et la couverture. L'intervalle ne garantit pas une précision pour chaque réalisation.

## Généraliser à une intégrale

Pour U uniforme sur [0,1]^d, l'intégrale de g sur ce cube vaut E[g(U)]. La moyenne des évaluations estime cette intégrale ; si la variance est finie, son erreur standard est σ_g/√N. L'exposant ne dépend pas directement de d, mais la variance et le coût d'évaluation peuvent fortement dépendre de la dimension.

Exemple : π = intégrale de 4/(1+x²) sur [0,1]. Comparer cette formulation lisse à l'indicatrice discontinue du disque. Le calcul de π est un banc de validation, pas une méthode compétitive pour obtenir ses décimales.

## Réduire la variance

La stratification répartit les tirages entre régions ; les variables antithétiques associent des évaluations négativement corrélées. L'échantillonnage préférentiel utilise une densité q et des poids p/q : E_p[g]=E_q[g p/q], sous condition de support et d'intégrabilité. Un mauvais choix de q peut augmenter la variance.

Les suites de Sobol couvrent l'espace avec une faible discrépance. Le quasi-Monte-Carlo déterministe n'a pas d'erreur standard i.i.d. ; des brouillages indépendants permettent d'estimer la dispersion entre répétitions. La vitesse dépend notamment de la régularité de l'intégrande et de sa dimension effective. Ne pas promettre un gain universel.

MCMC produit des échantillons dépendants d'une distribution cible : l'autocorrélation modifie la précision. SMC propage une population pondérée de particules, souvent avec rééchantillonnage. Ces méthodes ne sont pas interchangeables avec Sobol.

## Application radio : événements rares

Dans un modèle pédagogique de marge radio M = μ + σZ, Z normale standard, une coupure survient si M<0. La probabilité exacte est Φ(-μ/σ). Comparer simulation directe et échantillonnage préférentiel décalant la moyenne de Z vers la région de coupure. Pour une probabilité p, l'erreur relative de la fréquence vaut √((1-p)/(Np)). Zéro coupure observée ne prouve pas une probabilité nulle. Ce modèle synthétique ne constitue pas un budget de liaison.

[TP radio](tp_monte_carlo_radio_fr.ipynb)

## Calcul distribué

Des blocs de tirages indépendants peuvent être distribués. Additionner les comptages et les tailles de blocs, non les fréquences non pondérées. Utiliser SeedSequence.spawn pour séparer les flux pseudo-aléatoires. Mesurer le temps total, y compris les surcoûts de planification. À N fixé, davantage de workers ne réduit pas l'erreur statistique théorique.

[Script Dask](monte_carlo_distribue_fr.py)

## Questions de contrôle

- Pourquoi 100 fois plus de tirages ? Pour diviser l'erreur standard par dix.
- Pourquoi comparer plusieurs graines ? Une réalisation isolée peut masquer la dispersion.
- Pourquoi ne pas utiliser l'intervalle binomial pour Sobol déterministe ? Les points ne sont pas indépendants.
- Une simulation sans coupure prouve-t-elle la fiabilité ? Non.

## Sources

- [Owen, Monte Carlo theory, methods and examples](https://artowen.su.domains/mc/)
- [SciPy, Quasi-Monte Carlo](https://docs.scipy.org/doc/scipy/reference/stats.qmc.html)
- [NumPy, Parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html)
