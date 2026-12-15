# Qu’est-ce qui grandit au carré ?
Avec T jetons, l’attention dense sans masque calcule T × T scores par tête. Un masque causal en autorise T × (T + 1) / 2. Les deux nombres grandissent comme le carré de T. Une implémentation peut calculer aussi des cases masquées.
## Pendant le décodage
À contexte déjà traité, une nouvelle requête compare son vecteur q aux T clés précédentes et à la nouvelle clé. Elle forme une ligne de T + 1 scores. Le cache évite de reconstruire les anciennes clés et valeurs. Il reste à les consulter.
![Trois nouvelles lignes après huit jetons](transformer_cout_incremental_fr.svg)
Sur plusieurs étapes, les coûts s’additionnent. Pour m nouveaux jetons effectivement traités après T positions, on compte m × T + m × (m + 1) / 2 comparaisons par tête en attention complète avec cache.
## Trois nouvelles positions
Un préfixe compte huit jetons. Combien de scores sont autorisés au préremplissage ? Combien de comparaisons supplémentaires pour traiter les trois positions suivantes ?
**Corrigé.** Le triangle contient 36 scores. Les nouvelles lignes en comptent 9 + 10 + 11 = 30. La somme vaut 66, comme le triangle des onze positions. Ce décompte ne mesure ni les secondes ni les octets réellement lus par le matériel.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Construire une softmax par blocs
FlashAttention organise l’attention en blocs pour limiter les transferts de données entre niveaux de mémoire. On peut en comprendre le principe numérique avec une seule requête sans conserver la matrice entière des scores.
## Garder trois nombres par ligne scalaire
Pour chaque bloc, retenez son score maximal m. Soustrayez m à chaque score avant l’exponentielle. Additionnez ces exponentielles dans D et leurs produits par les valeurs dans N. La sortie vaut N / D. Pour une valeur vectorielle, N est un vecteur.
![Recaler les deux ensembles avant de diviser](transformer_softmax_blocs_fr.svg)
Pour fusionner deux blocs, choisissez le plus grand des deux maxima, M. Multipliez D et N de chaque bloc par exp(m - M) avant de les additionner. Cette étape remet les deux sommes à la même échelle.
## Retrouver la sortie de la page 164
Groupez les contributions 1 et 3 dans le premier bloc, 2 dans l’autre. Les valeurs sont 6, 10 et 4. Quelle sortie obtient-on ?
**Corrigé.** Le premier bloc donne D = 4/3 et N = 12. Le second donne D = 1 et N = 4. Son facteur de raccordement vaut 2/3. Le rapport final vaut (12 + 8/3) / (4/3 + 2/3) = 22/3. L’attention reste dense. L’ordre des opérations peut modifier les arrondis.
[Dao et coll. · FlashAttention](https://arxiv.org/abs/2205.14135)

# Mesurer une réponse complète
Un service démarre vite mais écrit lentement. Un second démarre plus tard et produit davantage de jetons par seconde. Lequel choisir pour un assistant qui répond parfois par un mot, parfois par une page ?
## Séparer les durées
Le délai jusqu’au premier jeton inclut ici l’attente et le traitement initial côté service. L’intervalle moyen entre jetons tient compte des suivants. Pour n jetons reçus, il existe n - 1 intervalles. Prenons deux scénarios fictifs à intervalles constants.
> A = 0,3 + 0,04 × (n - 1) s       B = 0,9 + 0,02 × (n - 1) s
Retrouvez la page 142. Avec un seul jeton A gagne. Après trente intervalles les deux durées atteignent 1,5 s. Au-delà, B termine le premier. Un délai supplémentaire de file peut déplacer ce croisement.
## À vous de choisir
Pour 51 jetons, calculez le temps de chaque service, puis ajoutez une file de 0,5 s à B uniquement. Lequel finit le premier ?
**Corrigé.** A met 2,3 s et B met 1,9 s avant la file. Avec attente, B met 2,4 s. A termine donc 0,1 s plus tôt. Un débit de décodage isolé ne suffisait pas à décider.
## Un protocole à défendre
Fixez les mêmes requêtes, le même matériel, les mêmes longueurs et la même règle de génération. Comparez au traitement sans réutilisation, puis avec cache à froid et à chaud. Notez le nombre de requêtes simultanées, le délai médian et le 95e centile, le débit reçu et la qualité. Les exemples de ce chapitre sont des calculs théoriques.
[Kwon et coll. · PagedAttention](https://arxiv.org/abs/2309.06180)

# Décider avec une marge de mémoire
Un service dispose de 3 Gio après retrait des poids et des autres espaces de travail. Réservez encore 256 Mio pour les imprévus. Reprenez les quatre lecteurs de la page 175 et des blocs de 16 jetons. Peut-on promettre 768 nouvelles positions traitées par lecteur ?
## Écrire la prévision avant la simulation
Notez la taille utile, le volume effectivement réservé par blocs, la marge et la politique de partage. Dans le simulateur joint, les valeurs par défaut reproduisent le cas de la page 175. Comparez le mode sans partage au mode qui mutualise les seuls blocs complets du préfixe.
> python3 simulateur_cache_kv_fr.py --reserve-mio 256 --partager
## Corriger la décision
**Corrigé.** Le budget exploitable vaut 2 816 Mio. Sans partage, les 4 096 Mio nécessaires le dépassent déjà. Avec partage autorisé, il reste 256 Mio après les 2 560 Mio initiaux. Cela donne 2 048 places supplémentaires au total, soit 512 par lecteur. La promesse de 768 positions est trop élevée.
## Défi de transfert
Une semaine plus tard, remplacez le préfixe par 4 095 jetons identiques. Seuls 4 080 jetons forment des blocs complets. Recalculez la marge avant de lancer le simulateur. Expliquez pourquoi une seule position de moins peut coûter plusieurs blocs.
**Corrigé.** Trois blocs supplémentaires occupent 6 Mio. Sur les 250 Mio restants, chaque groupe de quatre blocs coûte 8 Mio. On peut en ajouter 31, soit 496 jetons par lecteur.
Pour votre compte rendu, joignez les deux sorties, la règle de partage et une limite du modèle. La mémoire calculée ne garantit aucun délai de réponse. Les limites du modèle et la qualité de génération restent à vérifier séparément.
## Lectures de départ
Les deux manuels Understanding Attention et Understanding KV Cache de @techNmak ont inspiré ce parcours. Les liens au bas des pages renvoient aux travaux scientifiques utilisés pour les calculs et les mécanismes.
[Kwon et coll. · PagedAttention](https://arxiv.org/abs/2309.06180)
[Zheng et coll. · SGLang](https://arxiv.org/abs/2312.07104)
