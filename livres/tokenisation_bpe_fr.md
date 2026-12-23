# Du texte aux jetons : tokenisation et BPE

[Notebook associé](tp_tokenisation_bpe_fr.ipynb)

## Prédire avant de calculer
Un modèle ne reçoit pas des mots mais des identifiants. Unicode distingue points de code et octets UTF-8 ; un caractère visible peut contenir plusieurs points de code. Un tokenizer byte-level part des 256 octets, puis apprend des fusions fréquentes de paires adjacentes. Chaque fusion crée un symbole ; le budget de vocabulaire fixe le nombre de fusions. À l'inférence, appliquer les règles apprises dans leur ordre, sans réapprendre sur le texte de test.

WordPiece sélectionne ses unités selon un critère différent et utilise souvent une segmentation gloutonne ; Unigram apprend un modèle probabiliste de segmentations et élimine des unités. SentencePiece est un outil proposant notamment BPE et Unigram, non un quatrième objectif indépendant.

## Du jeton au vecteur
Pour un vocabulaire V et une largeur d, une matrice E de taille V×d associe un vecteur à chaque identifiant. Un vocabulaire plus grand peut réduire la longueur des séquences mais augmente la taille de cette matrice. Une attention dense traite un nombre quadratique de paires en longueur de séquence.

$$H=-\sum_i p_i\log p_i,\qquad \mathrm{PPL}=\exp(-N^{-1}\sum_i\log p(x_i|x_{<i})).$$

La perplexité par jeton n'est pas directement comparable entre tokenizers différents ; comparer par octet sur le même corpus avec une convention de vraisemblance cohérente. Mesurer aussi la longueur des séquences, la réversibilité et le coût mémoire. Le TP emploie un corpus minuscule, sans prétendre représenter les langues.

## Sources
[BPE pour la traduction neuronale](https://arxiv.org/abs/1508.07909) · [SentencePiece](https://arxiv.org/abs/1808.06226)

## Expérimenter
Avant d'exécuter le notebook, formuler une prédiction. Comparer aux résultats et expliquer les limites du modèle. Les données sont synthétiques.
