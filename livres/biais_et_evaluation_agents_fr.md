# Biais des LLM et équité des décisions agentiques

[TP](tp_biais_et_evaluation_agents_fr.ipynb)

Comparer des contextes appariés qui ne diffèrent que par un attribut pertinent pour l'audit, par exemple un marqueur de genre lorsque celui-ci ne devrait pas affecter la décision. Pour un modèle masqué, comparer les logits de candidats au même emplacement ; pour un modèle autorégressif, utiliser les log-vraisemblances conditionnelles des séquences avec une convention explicite de longueur. La différence de logits de deux candidats est leur log-rapport de probabilités sous une même softmax. Un écart ne prouve pas à lui seul une discrimination opérationnelle.

Mesurer les écarts de taux de décision et d'erreur sur des tâches appariées, avec intervalles de confiance par bootstrap des paires. Contrôler les fréquences lexicales, la tokenisation, les formulations et les variables légitimement pertinentes. Les analogies vectorielles ne constituent pas une preuve de raisonnement sémantique. Une intervention sur les activations peut modifier un biais mesuré, mais aussi dégrader la qualité ou déplacer le biais ; évaluer sur des contextes réservés et plusieurs métriques. Ne pas inférer les attributs sensibles des utilisateurs.

Pour un agent réseau, vérifier que les décisions dépendent des contraintes techniques et non de marqueurs personnels non pertinents. Le TP utilise des scores synthétiques, pas un modèle réel. [Mesure des biais](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/gender_bias_in_LLMs_part1.ipynb) · [Interventions](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/gender_bias_in_LLMs_part2.ipynb) · [Analogies](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/kingMinusManPlusWoman.ipynb).
