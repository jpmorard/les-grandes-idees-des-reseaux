# Observer les représentations internes des LLM

Complément au volume [De la prédiction à l'autonomie](de_la_prediction_a_l_autonomie_fr.md), inspiré des expériences de Mike X Cohen dans [Substack](https://github.com/jpmorard/Substack). Les expériences proposées ici sont originales et ne reproduisent pas les résultats de GPT-2-XL.

## 1. Comparer les représentations
Pour deux vecteurs non nuls, la similarité cosinus vaut x·y/(||x||||y||). La corrélation de Pearson est le cosinus des vecteurs centrés. Une translation peut donc modifier le cosinus sans modifier Pearson. Une similarité élevée n'établit ni causalité ni équivalence sémantique.

## 2. RSA : comparer deux espaces de dimensions différentes
Pour les mêmes n stimuli dans le même ordre, construire une matrice de similarité n×n dans chaque espace. Comparer les triangles supérieurs hors diagonale par corrélation de rang (Spearman). Les dimensions des embeddings peuvent différer. Les distances cosinus sont invariantes aux rotations orthogonales mais pas à toute transformation linéaire. Les paires ne sont pas indépendantes : permuter les identités des stimuli, pas les entrées isolées de la matrice. Une RSA élevée n'implique pas que les modèles réalisent les mêmes calculs.

Sources : [RSA partie 1](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/Cohen_RSA_LLMs_part1.ipynb), [partie 2](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/Cohen_RSA_LLMs_part2.ipynb).

## 3. Dimension effective
Pour une matrice d'activations centrée, calculer les valeurs propres λ_i de sa covariance. Une mesure possible est le participation ratio :
$$d_{\rm eff}=\frac{(\sum_i\lambda_i)^2}{\sum_i\lambda_i^2}.$$
Il vaut 1 pour un seul mode non nul et k pour k modes de variance égale. Il dépend des stimuli, du centrage et du nombre d'échantillons. Le rang empirique est au plus min(n-1,d). Comparer les couches avec les mêmes stimuli et un protocole de rééchantillonnage. Ne pas confondre cette mesure avec le nombre de neurones indispensables.

Source : [Effective dimensionality](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/effectiveDimensionality_GPT2xl.ipynb).

## 4. États cachés et interventions
Les hooks permettent d'observer les activations, par exemple Q, K, V ou les sorties MLP. Une sonde linéaire entraînée sur des états cachés peut prédire une propriété, mais cela ne démontre pas que le modèle l'utilise. Comparer à des baselines et à des labels permutés, avec des tâches réservées. Une intervention contrôlée (ablation, remplacement d'activation) peut tester un effet causal dans le contexte expérimental, avec contrôles de norme et de distribution. Une intervention hors distribution peut être trompeuse.

Le MLP d'un Transformer transforme chaque position, souvent par expansion puis contraction et activation non linéaire ; les architectures gated diffèrent du MLP GELU classique. Mesurer la séparabilité avant et après transformation ne suffit pas à identifier un concept unique dans un neurone.

Sources : [Hidden states](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/LLMbreakdown_4_hiddenStates.ipynb), [MLP](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/LLMbreakdown_6_MLP.ipynb).

## 5. Application à l'autonomie
Comparer un modèle avant et après SFT ou RL agentique sur des historiques identiques : choix d'outil, observation d'erreur, vérification, arrêt. Mesurer RSA et dimension effective par couche, puis entraîner une sonde sur des tâches distinctes. Contrôler longueur, position et format des appels. Tester une intervention sur les activations et mesurer succès vérifié, appels inutiles et violations. Une corrélation entre une représentation et la réussite ne prouve pas qu'elle est responsable de l'autonomie. Le TP synthétique ne constitue pas une expérience sur un LLM réel.

## 6. Autres pistes issues du dépôt
La quantification vectorielle résiduelle (RVQ) approxime un vecteur par une somme de codes successifs choisis sur les résidus ; elle diffère de la quantification scalaire des poids. [Notebook RVQ](https://github.com/jpmorard/Substack/blob/main/MLonLLMs/RVQ_explorations.ipynb).
Les tests de permutation et la fiabilité split-half complètent l'étude de la covariance et de l'information mutuelle. [Notebook covariance et information mutuelle](https://github.com/jpmorard/Substack/blob/main/DSUnpacked/covariance_and_mutualInformation.ipynb).

[TP RSA et dimension effective](tp_representations_llm_fr.ipynb)
