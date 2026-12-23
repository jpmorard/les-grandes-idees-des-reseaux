# Autonomie apprise, autonomie programmée et évaluation reproductible

Complément au [volume agents IA](de_la_prediction_a_l_autonomie_fr.md). Les principes sont indépendants des frameworks. Inspiration pour les tests hors ligne : [SystemDR, leçons 1–3](https://github.com/sysdr/langchain-ecosystem).

## 1. Isoler les performances du modèle et de l'orchestrateur

Un système agentique combine une politique apprise πθ, un orchestrateur C, des outils E et un vérificateur V. Un modèle simulé à réponses scriptées permet de tester les contrats, la composition, les erreurs, les budgets et les transitions sans appel distant. Il ne mesure pas la compétence d'un LLM réel.

Séparer trois niveaux : tests unitaires déterministes (schémas, permissions, ordre des messages), tests d'intégration en environnement isolé (effets réels des outils), évaluation statistique avec modèle réel (succès vérifié, coût, latence, récupération). Un schéma valide ne garantit pas une action correcte. Une sortie invalide peut déclencher une correction bornée ; un appel à effet externe ne doit être répété que si son idempotence ou son état est établi.

Conserver tâches, versions, graines lorsque disponibles, traces et verdicts. Les fournisseurs distants peuvent rester non déterministes. Réserver les tâches d'évaluation et éviter de sélectionner une configuration sur le test final.

## 2. Autonomie apprise versus programmée

Une politique apprise sélectionne une action en fonction de l'historique. Une stratégie programmée impose des transitions ou des règles de décision. Un graphe peut contenir des décisions apprises ; la distinction n'est donc pas une opposition entre bibliothèques. La mémoire, les outils et le contrôle externe augmentent les capacités disponibles sans modifier nécessairement les poids.

Pour mesurer les contributions, croiser deux politiques (initiale et post-entraînée) avec deux orchestrateurs (minimal et enrichi). Conserver outils, tâches, permissions et vérificateur identiques. Noter S_ij le taux de succès de la configuration i,j. L'effet moyen du modèle est ((S_10-S_00)+(S_11-S_01))/2 ; celui de l'orchestrateur est ((S_01-S_00)+(S_11-S_10))/2. L'interaction additive vaut S_11-S_10-S_01+S_00. Une interaction non nulle indique que les gains ne s'additionnent pas sur cette échelle. Utiliser des tâches appariées, des répétitions et un bootstrap par tâche. Les différences sont conditionnelles aux configurations testées, non des mesures universelles d'intelligence.

## 3. Optimiser conjointement modèle et orchestrateur

Pour une configuration (θ,C), maximiser le succès vérifié sous contraintes de coût, latence et sécurité. Une formulation possible est
$$\max_{\theta,C} E[S]\quad\text{sous}\quad E[K]\le B,\quad P(L>L_{\max})\le\alpha.$$
Les permissions et les interdictions d'actions dangereuses restent des contraintes externes non négociables. Comparer les fronts de Pareto plutôt que choisir arbitrairement une pondération unique. Une stratégie apprise peut remplacer une heuristique de planification, mais pas supprimer les contrôles d'autorisation.

Pour AGILAB, proposition expérimentale : conserver les mêmes workers et outils Dask, varier seulement la politique et les mécanismes de replanification ou de vérification. Mesurer aussi le coût de l'entraînement séparément du coût d'inférence. Les traces vérifiées peuvent alimenter une boucle SFT/RL ultérieure, sans apprentissage automatique implicite.

## Expérience

[TP factoriel](tp_autonomie_apprise_programmee_fr.ipynb) : données synthétiques appariées, estimation des effets et interaction, intervalles bootstrap. Aucun résultat sur un LLM réel n'est revendiqué.

## Sources et limites

Les trois guides publics SystemDR illustrent modèles simulés, composition et validation structurée : [1](https://github.com/sysdr/langchain-ecosystem/blob/main/lesson-01/guide.md), [2](https://github.com/sysdr/langchain-ecosystem/blob/main/lesson-02/guide.md), [3](https://github.com/sysdr/langchain-ecosystem/blob/main/lesson-03/guide.md). Le protocole factoriel et son application AGILAB sont des propositions originales, pas des résultats du cours.
