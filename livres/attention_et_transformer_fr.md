# Qui consulte quoi ?
Un modèle lit « Le lien ralentit ». Pour interpréter le dernier mot, il peut utiliser les deux précédents. Comment choisir ce qu’il va en retenir ? Reprenez le produit matriciel de la page 8 et la moyenne pondérée de la page 32.
## Trois rôles pour une même entrée
Un jeton est une unité du texte traité, parfois un fragment de mot. Pour le dessin, chaque mot forme un jeton. À l’entrée d’une couche, chaque ligne de X décrit une position. Trois matrices de paramètres apprises transforment ces lignes.
> Q = X Wq       K = X Wk       V = X Wv
La requête Q indique ce que cherche la position. La clé K sert à établir un score de compatibilité. La valeur V contient ce que cette position peut transmettre. Les poids dépendent de Q et de K. Le mélange porte sur V.
![Trois projections apprises pour les mêmes jetons](transformer_projections_qkv_fr.svg)
## À vous de calculer
X possède trois lignes et quatre colonnes. Wq et Wk ont quatre lignes et deux colonnes. Wv a quatre lignes et une colonne. Quelle forme aura la sortie de cette tête ?
**Corrigé.** Q et K ont la taille 3 × 2. Q multipliée par la transposée de K donne 3 × 3. Après calcul des poids, le produit par V, de taille 3 × 1, donne une sortie 3 × 1.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Pourquoi diviser le score ?
Deux représentations peuvent avoir un produit scalaire élevé simplement parce qu’elles ont beaucoup de coordonnées. La page 108 utilise une racine carrée. Voici l’hypothèse qui explique ce choix.
## Une estimation de la dispersion
Supposons que les produits de coordonnées soient indépendants, de moyenne nulle et de variance un. Le score brut additionne d produits. Sa variance vaut d et son écart-type vaut la racine de d. Diviser le score par cet écart-type lui donne une variance de un dans ce modèle simplifié.
> Score ajusté = produit scalaire de q et k / racine de d
![Une même ligne avant et après division par huit](transformer_echelle_scores_fr.svg)
Les représentations apprises peuvent être corrélées. Le facteur reste une règle de mise à l’échelle. Il ne garantit aucune variance particulière sur un texte donné.
## Quand une position prend presque tout
Pour deux scores 8 et 0, la première part après softmax vaut 1 / (1 + exp(-8)). Divisez maintenant les deux scores par 8, comme pour une tête de dimension 64. Quelle part obtient-on ?
**Corrigé.** La première part passe de 99,97 % à environ 73,11 %. Le second élément contribue davantage. Si tous les scores sont identiques, les diviser par un même nombre positif ne change aucune part.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Interdire de regarder la suite
Pendant l’entraînement, une ligne peut être calculée alors que les mots suivants sont déjà présents dans le tableau. Pour apprendre à prévoir le prochain jeton, cette ligne ne doit recevoir aucune information des positions futures.
## Le masque causal
Dans le décodeur étudié ici, la requête de rang i peut utiliser les clés de rang j inférieur ou égal à i. On exclut les autres scores avant la normalisation. On peut les représenter par moins l’infini, dont l’exponentielle vaut zéro par passage à la limite.
![Chaque ligne gagne une clé accessible](transformer_masque_causal_fr.svg)
Un score autorisé égal à zéro reçoit une contribution exp(0) = 1. Écrire zéro dans les cases interdites avant la softmax laisserait donc passer de l’information. Une ligne sans clé accessible demande un traitement explicite car la somme au dénominateur serait nulle.
## Vérification sur papier
Pour une séquence de quatre jetons, combien de couples requête-clé sont permis ? Supposons que la deuxième ligne n’ait que des scores autorisés égaux. Donnez ses quatre poids.
**Corrigé.** On compte 1 + 2 + 3 + 4 = 10 couples. À la deuxième ligne, deux poids valent 1/2 et les deux autres zéro. Le dernier mot peut changer sans modifier cette ligne.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Calculer toute une tête à la main
Pour alléger le calcul, prenons une seule coordonnée par requête et par clé. Le facteur de division vaut alors un. Chaque requête vaut 1. Les clés valent 0, ln(3) et ln(2). Les valeurs transportées sont 6, 10 et 4. Le logarithme naturel est l’inverse de l’exponentielle.
## De trois scores à trois lignes de poids
Chaque ligne de scores bruts est identique. Après exponentiation les contributions sont 1, 3 et 2. Le masque décide lesquelles compter. Les dénominateurs successifs sont donc 1, puis 4, puis 6.
![Chaque ligne répartit une unité de poids](transformer_poids_et_sorties_fr.svg)
> Dernière sortie = (1 × 6 + 3 × 10 + 2 × 4) / 6 = 22/3
Les trois lignes ne voient pas les mêmes positions. Le résultat de la deuxième ligne est 9. La première ne peut transmettre que 6.
## Changer une seule chose
Remplacez uniquement la dernière valeur par 16. Que deviennent les poids, puis les trois sorties ? Vérifiez dans le premier notebook.
**Corrigé.** Q et K restent fixes, les poids aussi. Les deux premières sorties valent encore 6 et 9. La troisième augmente de (16 - 4) × 2/6 = 4 et vaut 34/3. Modifier directement V est une intervention locale à cette tête.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Plusieurs têtes dans un même bloc
Une tête peut combiner les positions d’une manière, une autre leur donner des poids différents. Elles disposent de projections distinctes. Leurs sorties sont juxtaposées sur chaque ligne puis transformées par une matrice de sortie.
## D’où viennent les lignes ?
En auto-attention, requêtes, clés et valeurs viennent de la même séquence. En attention croisée, les requêtes peuvent venir du texte en cours de traduction, les clés et valeurs du texte source. Trois requêtes et cinq clés donnent quinze scores par tête avant masquage.
![Quatre sorties, une projection finale](transformer_multi_tetes_fr.svg)
Dans un bloc de Transformer, une connexion résiduelle additionne une transformation à son entrée. Un réseau de neurones agit ensuite sur chaque position. Les normalisations stabilisent les échelles. Leur emplacement varie selon le modèle.
## Vérifier les dimensions
Quatre têtes produisent chacune trois lignes de huit nombres. Quelle doit être la taille de la matrice de sortie pour additionner le résultat à une entrée de taille 3 × 24 ?
**Corrigé.** La juxtaposition donne 3 × 32. Une matrice 32 × 24 fournit les trois lignes de 24 composantes nécessaires. La somme résiduelle ne change pas la longueur de la séquence.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# La position et le sens des poids
Sans information de position, permuter ensemble les clés et leurs valeurs accessibles laisse inchangée la somme pondérée d’une requête fixe. Comment le modèle peut-il distinguer un voisin d’un mot plus éloigné ?
## Une rotation dépendant de la position
Le codage rotatif de position, souvent appelé RoPE, fait tourner des paires de coordonnées des requêtes et des clés. Dans un plan, prenons un quart de tour par position. Le vecteur (1, 0) devient (0, 1) puis (-1, 0).
Tourner simultanément les deux vecteurs du même angle préserve leur produit scalaire. Quand on les tourne d’angles différents, leur écart angulaire intervient. Les modèles emploient plusieurs fréquences pour représenter différentes distances.
## Un poids ne suffit pas à expliquer une prédiction
Une tête associe des poids 0,9 et 0,1 aux valeurs 0 et 100. Quelle position contribue le plus à la sortie ? Quelle conclusion peut-on tirer sur le mot finalement choisi ?
**Corrigé.** La première apporte zéro et la seconde dix. Le poids le plus élevé n’identifie donc pas forcément la contribution la plus forte. D’autres têtes et couches interviennent avant le choix final.
## Expérience à refaire
Dans le notebook, gardez Q et K fixes et modifiez une valeur. Recommencez en retirant un jeton entier. Cette fois les poids peuvent aussi changer, ainsi que les positions. Consignez séparément les deux effets.
[Su et coll. · RoFormer](https://arxiv.org/abs/2104.09864)
[Jain et Wallace · Interpréter les poids](https://arxiv.org/abs/1902.10186)
