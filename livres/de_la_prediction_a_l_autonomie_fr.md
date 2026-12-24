# De la prédiction à l'autonomie
## Mathématiques, entraînement et orchestration des agents IA

Projet de septième volume — première version textuelle. [TP pédagogique](tp_apprentissage_agentique_fr.ipynb).

## 1. Du LLM à l'agent autonome
Le préentraînement minimise la log-vraisemblance négative du prochain jeton. L'autonomie exige en plus une boucle observation, décision, action et vérification. Distinguer les poids appris, le contexte courant, la mémoire externe et l'orchestrateur. Une mise à jour de mémoire n'est pas un entraînement. Une action peut être une séquence de jetons structurée en appel d'outil ; l'environnement, et non le modèle seul, en détermine les effets.

## 2. MDP et POMDP
Un POMDP comprend états S, actions A, transitions P(s'|s,a), récompenses R, observations O, noyau d'observation Z(o|s',a), distribution initiale et facteur γ. L'agent ne connaît pas nécessairement s. Il conditionne sa politique πθ sur l'historique h des actions et observations. Son objectif est
$$J(\theta)=E_{\tau\sim\pi_\theta}\left[\sum_{t=0}^{T-1}\gamma^t r_t\right].$$
Une observation d'outil peut être incomplète ou erronée. La politique doit pouvoir demander une mesure, s'abstenir ou terminer. Un état de croyance est une distribution sur les états possibles, mise à jour par Bayes lorsque le modèle est connu.

## 3. SFT et imitation
Sur des trajectoires expertes, minimiser
$$L_{\rm SFT}=-\sum_t\log\pi_\theta(a_t^*|h_t).$$
Pour un LLM, sommer les log-probabilités des jetons de l'action et masquer les observations fournies par l'environnement. Inclure des erreurs d'outils et leurs corrections, pas uniquement des succès. L'imitation souffre du décalage entre états rencontrés par l'expert et états visités par le modèle. Séparer les tâches et environnements de test des données d'entraînement.

## 4. RLHF, RLAIF et DPO
Un modèle de récompense peut être ajusté sur des préférences entre trajectoires. Le modèle de Bradley-Terry donne P(a préféré à b)=sigmoid(r(a)-r(b)). Les préférences humaines ou produites par une IA sont des signaux imparfaits.
DPO optimise directement des paires préférée/rejetée relativement à une politique de référence :
$$L_{\rm DPO}=-E\log\sigma\left(\beta\left[\log\frac{\pi_\theta(y^+|x)}{\pi_{\rm ref}(y^+|x)}-\log\frac{\pi_\theta(y^-|x)}{\pi_{\rm ref}(y^-|x)}\right]\right).$$
DPO n'est pas en soi une interaction en ligne. Pour des trajectoires, ne compter que les décisions du modèle et préciser les hypothèses de comparaison.

## 5. PPO, GRPO et RLVR
Le gradient de politique REINFORCE utilise le produit du gradient de log-probabilité d'une action par un retour ou avantage. PPO emploie le rapport ρ=πθ/πancienne et l'objectif tronqué
$$E[\min(\rho A,\operatorname{clip}(\rho,1-\epsilon,1+\epsilon)A)].$$
Un critique peut estimer la valeur ; le clipping ne garantit pas une borne stricte de divergence. GRPO compare des trajectoires d'une même tâche, par exemple A_i=(R_i-moyenne R)/(écart-type R+ε). Il évite un critique appris distinct dans sa formulation classique. Un groupe de récompenses identiques n'apporte pas de contraste.
RLVR désigne l'usage de récompenses vérifiables, non un optimiseur particulier. Des tests unitaires ou contraintes QoS sont des exemples. Un vérificateur incomplet peut être exploité. Les recettes propriétaires ne sont pas déduites de ces méthodes publiques.

## 6. Récompenser le résultat ou le processus
Une récompense terminale mesure la réussite ; une récompense intermédiaire peut guider l'exploration mais aussi introduire des biais. Le shaping potentiel γΦ(s')-Φ(s) préserve les politiques optimales sous les hypothèses usuelles de MDP et de traitement des états terminaux. Un juge de processus peut se tromper. Séparer les vérificateurs d'entraînement et d'évaluation ; contrôler les faux succès.

## 7. Apprendre à utiliser des outils
Définir un schéma d'actions typées, les arguments, les erreurs et les permissions. Entraîner sur des appels utiles, des réponses d'erreur, des demandes de clarification et l'arrêt. Un outil ne doit pas être exécuté simplement parce que le modèle l'a proposé. Valider les paramètres et appliquer les autorisations hors du modèle. Traiter les résultats externes comme des données non fiables, notamment les injections d'instructions.

## 8. Planification et RL hiérarchique
Une politique de haut niveau sélectionne un sous-objectif ou une option ; une politique de bas niveau exécute des actions jusqu'à une condition d'arrêt. Un DAG décrit des dépendances, pas nécessairement une politique optimale. Comparer plan fixe, replanification et politique hiérarchique à budget égal. Un plan doit être révisé quand une observation invalide ses hypothèses.

## 9. Attribution du crédit à long horizon
Le retour G_t est la somme actualisée des récompenses futures. Une baseline indépendante de l'action réduit la variance du gradient sans changer son espérance. Une erreur précoce peut n'être visible qu'à la fin. Curriculum, exploration et récompenses intermédiaires peuvent aider. Mesurer la réussite par longueur de tâche et la récupération après erreur, pas seulement la précision d'une action isolée.

## 10. Mémoire, autocorrection et apprentissage continu
Distinguer mémoire de travail, récupération documentaire, journal d'expériences et réentraînement. Une boucle vérifier-corriger doit disposer d'un signal indépendant : répéter une réponse ne suffit pas. Pour réentraîner, filtrer les trajectoires, protéger les données sensibles, versionner le dataset, évaluer sur des tâches réservées et surveiller l'oubli catastrophique. Une politique de retour arrière doit être disponible.

## 11. Multi-Agent Reinforcement Learning
Plusieurs politiques peuvent coopérer ou se concurrencer. L'environnement vu par un agent évolue lorsque les autres apprennent. L'entraînement centralisé et l'exécution décentralisée (CTDE) permettent d'exploiter davantage d'information pendant l'entraînement. VDN somme des valeurs locales ; QMIX utilise un mélange monotone pour permettre une sélection gloutonne décentralisée sous ses hypothèses. Le partage d'une récompense ne garantit pas une coordination efficace. Mesurer communication, conflits et coût.

## 12. Orchestration distribuée avec AGILAB
Proposition d'architecture, non description d'une fonctionnalité déjà déployée : un orchestrateur construit un DAG, attribue les tâches à des workers Dask, conserve les résultats et vérifie les contraintes. Journaliser identifiant de tâche, version de politique, observation, action, résultat, latence, coût et verdict. Utiliser des clés d'idempotence, des checkpoints et des budgets. Les trajectoires peuvent alimenter une boucle SFT/RL distincte. Ne pas confondre accélération du calcul et amélioration de la politique.

### Étude de synthèse : Tokki, AGILAB et RIP (Réseau d’Infrastructure Privé)

[Architecture d’intelligence plurielle, distribuée et gouvernée](intelligence_plurielle_distribuee_fr.md) : PiaOps (Plateforme IA opérationnelle), trois niveaux d’orchestration et dimensions transversales de confiance et de résilience.

## 13. Évaluer fiabilité et sécurité
Mesurer taux de succès vérifié, coût, latence, violations, taux de récupération, escalades et réussite par horizon. Pour N étapes indispensables indépendantes de probabilité p, la réussite vaut p^N. Cette hypothèse ne décrit pas les dépendances ni les corrections. Tester pannes d'outils, observations trompeuses, tâches hors distribution et contraintes d'accès. Les actions irréversibles exigent des contrôles externes et, selon le risque, une validation humaine.

## 14. Optimiser conjointement autonomie, coût et latence
Exemple de récompense : succès vérifié moins coût des appels et du temps. Les contraintes de sécurité ne doivent pas être réduites à de simples pénalités échangeables contre un succès. Formuler une optimisation sous contraintes, comparer les fronts de Pareto et publier les hypothèses. Le TP compare imitation et gradient de politique sur un environnement synthétique où une mesure permet d'éviter une décision coûteuse. Il ne constitue pas un entraînement de LLM réel.

## Références
- [PPO](https://arxiv.org/abs/1707.06347)
- [InstructGPT](https://arxiv.org/abs/2203.02155)
- [ReAct](https://arxiv.org/abs/2210.03629)
- [Toolformer](https://arxiv.org/abs/2302.04761)
- [DPO](https://arxiv.org/abs/2305.18290)
- [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050)
- [Reflexion](https://arxiv.org/abs/2303.11366)
- [DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [QMIX](https://arxiv.org/abs/1803.11485)
- [VDN](https://arxiv.org/abs/1706.05296)

## Approfondissements

[Six axes scientifiques : Agentic RL, SFT, credit assignment, test-time compute, continual learning et lois d'échelle](approfondissements_autonomie_agentique_fr.md) · [TP horizon, budget et GAE](tp_horizon_et_budget_agentique_fr.ipynb).

[Observer les représentations internes des LLM : RSA, dimension effective et interventions](representations_internes_llm_fr.md) · [TP](tp_representations_llm_fr.ipynb).

## Compléments statistiques et évaluation

- [Loi de Zipf et distribution des tokens](zipf_et_tokens_fr.md) · [TP](tp_zipf_et_tokens_fr.ipynb)
- [Biais des LLM et équité des décisions agentiques](biais_et_evaluation_agents_fr.md) · [TP](tp_biais_et_evaluation_agents_fr.ipynb)
- [Quantification vectorielle résiduelle et dépendances statistiques](rvq_et_information_mutuelle_fr.md) · [TP](tp_rvq_et_information_mutuelle_fr.ipynb)

## Évaluation de l'autonomie apprise et programmée

[Principes et protocole factoriel](autonomie_apprise_programmee_fr.md) · [TP](tp_autonomie_apprise_programmee_fr.ipynb).

[Authentification statistique des images générées par IA](authentification_images_ia_fr.md).
