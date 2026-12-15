# Du jeton aux octets
Combien de mémoire faut-il réserver à une conversation ? Reprenez la page 123. Pour une séquence de T positions, notons L le nombre de couches, H le nombre de têtes de clés et valeurs par couche, d leur largeur et b le nombre d’octets par composante.
## Compter les deux vecteurs
Chaque position mémorise une clé et une valeur par tête et par couche. Pour des dimensions identiques dans toutes les couches et une même précision pour les deux vecteurs, le stockage logique se calcule par produit.
> Octets du cache = 2 × L × H × d × b × T
![Une position dans une couche de huit têtes KV](transformer_octets_par_couche_fr.svg)
Un kibioctet (Kio) vaut 1 024 octets. Un mébioctet (Mio) vaut 1 024 Kio et un gibioctet (Gio) vaut 1 024 Mio. Les poids du modèle et les espaces de calcul temporaires sont comptés séparément.
## Une autre architecture
Prenez 16 couches, 4 têtes de clés et valeurs, 64 composantes et 2 octets. Calculez le coût d’une position puis de 2 048 positions.
**Corrigé.** Une position occupe 16 384 octets, soit 16 Kio. Les 2 048 positions occupent 32 Mio. Avec trois séquences identiques en longueur, sans partage, le total atteint 96 Mio.
[Shazeer · Décodage multi-requêtes](https://arxiv.org/abs/1911.02150)

# Combien de têtes faut-il compter ?
Une tête de requête compare sa requête à une série de clés. Plusieurs têtes de requêtes peuvent utiliser la même série. Cette décision appartient à l’architecture du modèle.
## Trois organisations
Dans l’attention multi-têtes classique (MHA), chaque tête de requête a ses propres clés et valeurs. Dans l’attention groupée (GQA), un groupe de têtes les partage. Dans l’attention multi-requêtes (MQA), toutes les requêtes d’une couche partagent une seule tête de clés et valeurs.
![Quelle tête KV chaque requête utilise-t-elle ?](transformer_partage_tetes_fr.svg)
À largeur et précision fixes, le stockage suit le nombre de têtes de clés et valeurs. Chaque tête de requête conserve son propre vecteur de recherche et peut attribuer des poids différents aux mêmes positions.
## Comparer à hypothèses égales
Reprenez les 32 Mio de la page précédente avec quatre têtes de requêtes. Quelle taille logique obtient-on avec deux têtes de clés et valeurs, puis une seule ?
**Corrigé.** On passe à 16 Mio puis à 8 Mio. Il s’agit d’une comparaison de configurations. Changer ce paramètre dans le calculateur ne transforme pas les poids d’un modèle existant et ne prédit pas la qualité de ses réponses.
[Shazeer · Décodage multi-requêtes](https://arxiv.org/abs/1911.02150)
[Ainslie et coll. · GQA](https://arxiv.org/abs/2305.13245)

# Une conversation de 8 192 jetons
Plaçons-nous dans un décodeur de 32 couches et 32 têtes de requêtes. Chaque vecteur possède 128 composantes stockées sur deux octets. Faisons varier uniquement le nombre de têtes de clés et valeurs.
## Retrouver un gibioctet sans calculatrice
Avec huit têtes de clés et valeurs, une couche ajoute 2 × 8 × 128 × 2 = 4 096 octets par position. Les 32 couches ajoutent 128 Kio. Multiplier par 8 192 donne 1 048 576 Kio, soit exactement 1 Gio.
![Volume logique selon le nombre de têtes KV](transformer_memoire_architectures_fr.svg)
Pour une séquence donnée, passer de 32 à 8 têtes de clés et valeurs divise le volume par quatre. Passer de huit têtes à une le divise encore par huit.
## Budget inverse
Après réservation de toute la mémoire hors cache, il reste 3 Gio pour les vecteurs. Combien de positions entières peut-on conserver au total en GQA avec huit têtes ? Et si les conversations sont au nombre de six, toutes de même longueur, sans partage ?
**Corrigé.** Le budget contient 24 576 positions, soit 4 096 par conversation. Cette borne ignore les blocs partiellement remplis et les limites de longueur du modèle. La page suivante introduit le premier de ces deux effets.
[Ainslie et coll. · GQA](https://arxiv.org/abs/2305.13245)

# Des blocs pour des longueurs variables
Une conversation grandit sans que sa taille finale soit connue. Réserver immédiatement sa longueur maximale peut immobiliser beaucoup de mémoire. PagedAttention organise les clés et valeurs en blocs que le moteur peut placer à différents endroits.
## Deux numérotations
La table d’une requête relie chaque numéro de bloc logique à un bloc physique. Le modèle conserve l’ordre des jetons même si les blocs physiques de cette requête ne sont pas voisins. Les positions non occupées du dernier bloc restent réservées dans le modèle de calcul ci-dessous.
![Les cases claires sont réservées mais vides](transformer_blocs_pagination_fr.svg)
> Places réservées = taille du bloc × plafond(longueur / taille du bloc)
## Trois conversations
Avec des blocs de 16 positions, trois conversations de 17, 31 et 32 positions sont stockées sans partage. Combien de blocs faut-il ? Combien de places restent inutilisées ?
**Corrigé.** Chacune utilise deux blocs. Les six blocs offrent 96 places pour 80 positions utiles. Les 16 places libres représentent 2 Mio à 128 Kio par position. Une place libre dans un bloc privé ne peut pas automatiquement servir une autre requête.
[Kwon et coll. · PagedAttention](https://arxiv.org/abs/2309.06180)

# Un préfixe commun à quatre lecteurs
Quatre requêtes traitent chacune 8 192 jetons. Leurs 4 096 premiers jetons décrivent le même document. On suppose le partage autorisé et compatible, les blocs complets et le coût de 128 Kio par position.
## Une copie du document, quatre suites
Sans partage, le cache occupe 4 Gio. Une copie commune du préfixe consomme 512 Mio. Les quatre suites privées occupent chacune 512 Mio. La somme atteint 2,5 Gio. Le partage économise 1,5 Gio dans cet exemple.
![Quatre conversations avec une première moitié identique](transformer_prefixe_commun_fr.svg)
Chaque requête consulte encore ses propres 8 192 positions. La mise en commun de blocs ne réduit pas la longueur logique de la séquence. Le partage entre utilisateurs dépend des règles d’isolation du service. Un contenu identique ne vaut pas autorisation.
## Quelle marge reste-t-il ?
La réserve totale est de 3 Gio. Les quatre conversations progressent au même rythme. De combien de positions chacune peut-elle encore grandir si les nouvelles allocations sont des blocs de 16 positions ?
**Corrigé.** Les 512 Mio restants financent 4 096 positions supplémentaires au total. Chacun reçoit 1 024 positions, soit 64 blocs. Aucun autre coût n’est inclus dans cette réserve.
[Zheng et coll. · SGLang](https://arxiv.org/abs/2312.07104)
[Kwon et coll. · PagedAttention](https://arxiv.org/abs/2309.06180)

# Garder, transférer ou recalculer ?
Le moteur manque de mémoire rapide. Il peut évincer des blocs réutilisables, les conserver en mémoire hôte ou réduire la précision des vecteurs. Ces opérations n’ont pas les mêmes conséquences.
## Comparer deux durées
Supposons que 512 Mio soient à rapatrier sur un lien offrant effectivement 16 Gio/s dans ce sens. Le transfert seul prend 0,5 / 16 seconde, soit 31,25 ms. Ajoutons 4 ms de préparation, sans recouvrement avec le calcul. Supposons que le recalcul prenne 28 ms.
> Durée de retour = préparation + volume / débit effectif
## À partir de quel débit changer de décision ?
Il reste 24 ms pour transporter 0,5 Gio si l’on veut égaler les 28 ms du recalcul. Trouvez le débit d’égalité. Comparez ensuite les deux options à 16 Gio/s.
**Corrigé.** Le débit d’égalité vaut environ 20,83 Gio/s. À 16 Gio/s, le retour prend 35,25 ms. Sur ces hypothèses, recalculer est plus rapide. Un transfert anticipé pourrait modifier le classement.
## Pourquoi vérifier la qualité ?
Une clé quantifiée peut modifier les scores et donc les poids de plusieurs positions. Une valeur quantifiée agit sur le mélange. Réduire la précision de 16 à 8 bits divise par deux les octets bruts des composantes. Les échelles, les données conservées à plus haute précision et les métadonnées s’ajoutent au budget.
Retirer une position encore nécessaire à l’attention complète impose de la reconstruire pour garder le même calcul. La laisser de côté revient à changer le contexte utilisé.
[Sheng et coll. · FlexGen](https://arxiv.org/abs/2303.06865)
[Liu et coll. · KIVI](https://arxiv.org/abs/2402.02750)
