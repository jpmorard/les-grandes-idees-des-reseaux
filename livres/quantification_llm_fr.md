# Quantification : mémoire, erreur et vitesse

[Notebook associé](tp_quantification_llm_fr.ipynb)

## Prédire avant de calculer
Pour une quantification affine, choisir une échelle s>0 et un zéro entier z. Arrondir x/s+z puis saturer entre q_min et q_max. Reconstruire par s(q-z). Sans saturation, l'erreur absolue d'arrondi est au plus s/2.

La quantification symétrique signée utilise souvent z=0. Avec b bits et q_max=2^(b-1)-1, prendre s=max|x|/q_max. Les valeurs extrêmes augmentent le pas et peuvent dégrader les petites valeurs. Une échelle par groupe réduit ce problème mais ajoute des métadonnées.

## Du poids au calcul
Pour N poids à b bits, la taille idéale vaut Nb/8 octets ; ajouter échelles, alignement, cache KV, activations et mémoire temporaire. Le TP simule la reconstruction, sans empaquetage ni noyau accéléré : il ne mesure donc pas une vitesse INT4 réelle.

GPTQ utilise des informations de courbure approximatives pour compenser les erreurs de quantification des poids ; AWQ exploite les activations pour protéger les poids importants. FP8 est un format flottant, distinct d'INT8. PTQ quantifie après entraînement, QAT simule les effets pendant l'entraînement. Comparer perplexité sur corpus indépendant, tâches métier, mémoire et débit à batch et contexte fixés. Une réduction de mémoire ne garantit pas une accélération.

[GPTQ](https://arxiv.org/abs/2210.17323) · [AWQ](https://arxiv.org/abs/2306.00978)

## Expérimenter
Avant d'exécuter le notebook, formuler une prédiction. Comparer aux résultats et expliquer les limites du modèle. Les données sont synthétiques.
