# Attention latente : compresser le cache KV

[Notebook associé](tp_attention_latente_mla_fr.ipynb)

## Prédire avant de calculer
Dans une attention multi-têtes, chaque position conserve clés et valeurs. Pour H têtes KV de largeur d, L couches, T positions et b octets par composante, le cache dense vaut 2LTHdb octets hors métadonnées.

MLA (Multi-Head Latent Attention) projette l'état caché vers un latent c de largeur r, puis reconstruit les composantes de clés et valeurs par des projections apprises. La partie positionnelle RoPE découplée exige un cache supplémentaire de largeur d_R dans l'architecture DeepSeek-V2. Le budget idéal devient LT(r+d_R)b. Ce n'est pas une compression sans perte d'un modèle MHA arbitraire : l'architecture est entraînée avec cette factorisation.

## Absorber les projections
Si k=W_K c, alors q^T k=(W_K^T q)^T c. De même, une somme pondérée de valeurs W_V c peut être projetée après la somme. Les composantes positionnelles doivent être traitées séparément. Le gain réel dépend des noyaux, du batch et des dimensions.

[Cache KV](dimensionner_le_cache_kv_fr.md) · [DeepSeek-V2](https://arxiv.org/abs/2405.04434)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
