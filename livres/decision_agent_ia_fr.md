# Décider sous incertitude : risque et agents IA

[Notebook associé](tp_decision_agent_ia_fr.ipynb)

## Prédire avant de calculer
Un agent réseau estime la probabilité p d'une panne. Ne rien faire coûte 100 en cas de panne et zéro sinon. Intervenir coûte 8 sans panne et 3 avec panne. Les risques attendus sont 100p et 8(1-p)+3p. Intervenir si p>8/105. Le seuil n'est pas 0,5.

$$a^*(x)=\arg\min_a\sum_y P(y|x)L(a,y).$$

Les coûts sont pédagogiques, pas des valeurs terrain. Ajouter une action de mesure ou d'escalade nécessite d'évaluer son coût et l'information attendue. Une contrainte de sécurité peut interdire une action même si son risque moyen est faible.

## Calibrer avant de décider
Une probabilité calibrée de 0,2 signifie qu'environ 20 % des cas comparables sont positifs. Le score de Brier est la moyenne de (p-y)². Examiner aussi la fiabilité par classes de probabilité, la discrimination et les coûts réalisés. Séparer apprentissage, calibration et test dans le temps ; tester les changements de régime. L'abstention et la validation humaine doivent être explicites. Une décision séquentielle peut nécessiter un MDP ou un POMDP plutôt qu'une décision myope.

[Prérequis : science des données et décisions réseau](science_des_donnees_et_decisions_reseau_fr.md) · [Calibration des réseaux modernes](https://arxiv.org/abs/1706.04599)

## Expérimenter
Avant d'exécuter le notebook, formuler une prédiction. Comparer aux résultats et expliquer les limites du modèle. Les données sont synthétiques.
