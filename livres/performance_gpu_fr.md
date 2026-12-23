# GPU, CUDA et modèle Roofline

[Notebook associé](tp_performance_gpu_fr.ipynb)

## Prédire avant de calculer
Un GPU organise des threads en blocs, exécutés sur des multiprocesseurs (SM chez NVIDIA). Un warp NVIDIA regroupe 32 threads ; des branches divergentes peuvent réduire l'efficacité. Registres, mémoire partagée, caches et mémoire globale ont des capacités et des coûts distincts. Les Tensor Cores accélèrent certaines opérations matricielles selon le format et l'architecture.

## Compter les opérations et les octets
Pour C=A B avec matrices carrées n×n, le calcul représente environ 2n³ FLOP (une multiplication-addition compte deux opérations). Avec éléments de b octets, le trafic minimal idéal pour lire A et B et écrire C est 3bn² octets. L'intensité arithmétique idéale est donc 2n/(3b). Le trafic réel peut être supérieur.

$$P\leq\min(P_{\rm crête}, B_{\rm mémoire}I).$$

Le point de bascule est P_crête/B_mémoire. Un décodage à petit batch peut être limité par la lecture des poids ; un GEMM à grand batch réutilise davantage les données. Le modèle Roofline donne un plafond, pas une prédiction exacte. Mesurer synchronisation, échauffement, précision, formes et bande passante effective. CUDA est propre à NVIDIA ; sur Apple Silicon, Metal/MLX et la mémoire unifiée nécessitent d'autres mesures.

[Prérequis : coût de l'inférence](cout_inference_transformer_fr.md) · [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/) · [Roofline](https://doi.org/10.1145/1498765.1498785)

## Expérimenter
Avant d'exécuter le notebook, formuler une prédiction. Comparer aux résultats et expliquer les limites du modèle. Les données sont synthétiques.
