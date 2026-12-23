# Approfondissements scientifiques de l'autonomie agentique

[Volume principal](de_la_prediction_a_l_autonomie_fr.md) · [TP horizon et allocation](tp_horizon_et_budget_agentique_fr.ipynb)

## 1. Agentic RL : optimiser des trajectoires interactives
La probabilité d'une trajectoire factorise la politique et la dynamique de l'environnement. Si celle-ci ne dépend pas de θ, le gradient du retour s'écrit
$$\nabla J=E[\sum_t \nabla\log\pi_\theta(a_t|h_t)G_t]$$
pour un objectif non actualisé (pour un objectif actualisé depuis l'origine, inclure γ^t avec G_t actualisé depuis t). Les observations des outils ne sont pas des actions du modèle. Pour une action composée de jetons, sa log-probabilité est la somme des log-probabilités conditionnelles des jetons. Ne pas rétropropager dans le résultat externe comme s'il avait été généré par la politique.

Une boucle d'entraînement collecte des tâches, exécute des rollouts isolés, calcule des récompenses, optimise la politique et évalue sur des tâches réservées. Les trajectoires peuvent être coûteuses ; distinguer coût de génération, coût des outils et coût d'optimisation. Un vérificateur doit contrôler les effets réels, pas uniquement la déclaration de succès. Utiliser des environnements réinitialisables et des limites d'action.

## 2. Agentic SFT : apprendre des traces
Une trace contient objectif, historique, action typée, résultat, état de vérification et éventuellement décision de reprise. Le dataset doit inclure des échecs récupérables, des outils indisponibles, des actions interdites et des arrêts justifiés. Masquer les tokens des observations et du contexte dans la perte ; inclure les tokens des décisions de l'assistant. Éviter les fuites entre variantes d'une même tâche dans les partitions.

L'imitation peut amplifier les erreurs : si la probabilité conditionnelle d'une erreur à chaque étape est ε, la probabilité d'au moins une erreur en N étapes vaut 1-(1-ε)^N sous hypothèse constante. Cela ne mesure pas directement l'échec final si la récupération est possible. DAgger propose d'agréger les états visités par l'apprenant et de demander une action experte ; son adaptation aux LLM nécessite un oracle ou une annotation fiable.

## 3. Credit assignment : du résultat aux décisions
Pour une politique avec critique V, l'erreur TD est
$$\delta_t=r_t+\gamma V(h_{t+1})-V(h_t).$$
L'avantage GAE agrège les erreurs :
$$\hat A_t=\sum_{l\geq0}(\gamma\lambda)^l\delta_{t+l}.$$
À la terminaison, V vaut zéro ; à une troncature de collecte, distinguer le bootstrap d'une vraie fin. λ règle le compromis biais-variance lorsque V est approximatif. Une récompense finale peut être propagée à toutes les actions, mais ne révèle pas à elle seule leur causalité. Tester des interventions contrôlées : rejouer un préfixe et changer une décision, avec plusieurs graines. Les différences de retour dépendent aussi de la politique de continuation.

Pour GRPO, comparer les trajectoires d'une même tâche ; si les récompenses sont toutes identiques, le signal relatif est nul. Une normalisation par groupe peut modifier la pondération entre tâches. Évaluer les effets sur les tâches rares et difficiles.

## 4. Test-time compute : allouer un budget
Le calcul à l'inférence ne modifie pas nécessairement les poids. Best-of-N génère plusieurs candidats et choisit avec un vérificateur. Si chaque essai indépendant réussit avec probabilité p et si le vérificateur est parfait, la probabilité d'au moins un succès est 1-(1-p)^N. Les corrélations entre candidats et les erreurs du juge réduisent l'intérêt de cette formule.

Une politique de contrôle peut choisir continuer, vérifier, changer de stratégie ou terminer. Pour une utilité de succès U et un coût c par essai, la valeur marginale idéale du (N+1)-ième essai est U p(1-p)^N-c. Arrêter lorsque cette valeur devient négative dans ce modèle simplifié. En pratique estimer le gain conditionnel à l'historique, tenir compte des budgets et des contraintes de sécurité. Comparer recherche arborescente, échantillonnage et replanification à coût total égal.

## 5. Continual learning : apprendre sans oublier
Distinguer mémoire externe, adaptation du contexte et mise à jour des poids. Un buffer de replay conserve des exemples anciens ; une pénalisation de type EWC peut limiter les changements des paramètres importants :
$$L=L_{\rm nouveau}+\frac{\lambda}{2}\sum_j F_j(\theta_j-\theta_j^*)^2.$$
F_j est une approximation diagonale d'information de Fisher, pas une mesure universelle d'importance. Comparer replay, adaptation légère et réentraînement sur des tâches anciennes et nouvelles. Mesurer l'oubli par la différence de performance sur les tâches anciennes avant et après adaptation. Versionner les données, retirer les secrets et contrôler les droits d'utilisation. Ne pas déployer automatiquement une politique issue de traces non vérifiées.

## 6. Agentic scaling laws : mesurer plutôt que supposer
Il n'existe pas de loi universelle reliant nombre de paramètres, budget d'inférence et autonomie. Définir un horizon opérationnel : durée humaine de référence, nombre d'actions, ou complexité de dépendances. Ces mesures ne sont pas interchangeables. Estimer la probabilité de réussite sur des tâches indépendantes, avec intervalles de confiance et stratification par difficulté.

Un modèle jouet sans récupération donne p^N. Avec une tentative supplémentaire indépendante par étape, détectée parfaitement, la réussite locale devient 1-(1-p)^2, au prix d'un coût supplémentaire moyen de 1-p par étape visitée. Ces hypothèses sont fortes. Ajuster éventuellement une régression logistique de succès sur log(horizon), log(budget) et leurs interactions, puis vérifier sur des horizons réservés. Ne pas extrapoler une courbe ajustée au-delà des données sans quantifier l'incertitude.

## Protocole expérimental commun
Comparer à budget et environnement identiques : imitation seule, imitation + RL, et politique avec vérification à l'inférence. Rapporter succès vérifié, coût, temps, violations, récupération, dispersion entre graines et taux d'abstention. Les résultats d'un environnement tabulaire ne prouvent pas la performance d'un LLM. Pour AGILAB, journaliser les DAG, appels, versions et coûts ; isoler les workers et vérifier les résultats avant toute collecte destinée à l'entraînement.

## Références
- [DAgger](https://arxiv.org/abs/1011.0686)
- [Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438)
- [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314)
- [Overcoming catastrophic forgetting](https://arxiv.org/abs/1612.00796)
- [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499)
- [DeepSeekMath](https://arxiv.org/abs/2402.03300)
