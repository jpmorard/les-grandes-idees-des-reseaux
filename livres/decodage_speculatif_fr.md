# Décodage spéculatif : accélérer sans changer la loi

[Notebook associé](tp_decodage_speculatif_fr.ipynb)

## Prédire avant de calculer
Un petit modèle propose des jetons suivant q ; le modèle cible évalue p aux mêmes préfixes. Pour un jeton proposé x, accepter avec probabilité min(1,p(x)/q(x)). En cas de rejet, tirer dans la loi résiduelle normalisée proportionnelle à max(p-q,0). Recommencer au nouveau préfixe. Si toutes les propositions sont acceptées, tirer un jeton supplémentaire du modèle cible.

## Pourquoi la loi est conservée
La masse acceptée en x est min(p(x),q(x)). La probabilité totale de rejet est R=1-somme min(p,q). La masse de correction vaut max(p(x)-q(x),0). Leur somme vaut p(x). Si R=0, aucun rejet ne survient. Ce raisonnement s'applique conditionnellement à chaque préfixe ; le TP vérifie le cas d'une distribution fixe.

Avec γ propositions et un taux conditionnel constant α, le nombre moyen de jetons produits par vérification est somme de α^k pour k=0 à γ. Le gain simplifié est cette somme divisée par 1+γc, où c est le coût relatif d'une proposition et la vérification groupée est supposée coûter un pas cible. Mesurer plutôt la latence réelle, les transferts mémoire et les effets du batch.

Medusa et EAGLE proposent d'autres mécanismes de prédiction ; la conservation exacte de la loi dépend de la procédure de vérification utilisée.

[Prérequis : génération autorégressive](generation_autoregressive_fr.md) · [Article fondateur](https://arxiv.org/abs/2211.17192)

## Expérimenter
Avant d'exécuter le notebook, formuler une prédiction. Comparer aux résultats et expliquer les limites du modèle. Les données sont synthétiques.
