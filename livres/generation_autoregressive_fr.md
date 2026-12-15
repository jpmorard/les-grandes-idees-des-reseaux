# À quel moment connaît-on le mot suivant ?
Le modèle reçoit trois jetons. Il attribue des scores aux jetons possibles du vocabulaire. Une règle de sélection, par exemple choisir le plus probable, donne le quatrième jeton. Pour obtenir le cinquième, il faut maintenant traiter le quatrième.
## Deux phases d’une requête
Le préremplissage, ou prefill, traite le texte initial. Le masque permet de calculer ensemble les lignes d’une couche. La dernière fournit, après les couches suivantes et la projection finale, la distribution qui sert à choisir le premier jeton généré.
![Cinq jetons produits en quatre étapes après le préremplissage](transformer_decodage_fr.svg)
Le décodage autorégressif réutilise la sortie précédente comme entrée. Pour une requête isolée, il faut attendre le choix d’un jeton avant de traiter ce jeton. Pendant un entraînement sur texte connu, les cibles décalées sont déjà disponibles.
## Compter avant de chronométrer
On veut produire cinq nouveaux jetons. Combien d’étapes de décodage suivent le préremplissage si chaque étape donne exactement un jeton et si l’on s’arrête dès le cinquième choix ?
**Corrigé.** Quatre étapes. Le premier choix vient du préremplissage. Après le cinquième choix, les clés et valeurs du tout dernier jeton choisi peuvent encore manquer au cache.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Que peut-on réutiliser ?
Reprenons les trois lignes de la page 164. Lorsqu’on ajoute une quatrième ligne, les trois anciennes n’ont toujours pas le droit de la consulter. Avec un modèle causal déterministe et des positions inchangées, leurs représentations restent donc valables.
## Ce que garde une couche
Le cache conserve les clés et les valeurs des positions déjà traitées. Pour le nouveau jeton, on calcule sa requête, sa clé et sa valeur. On rend la nouvelle paire accessible avant de calculer la sortie. Les anciennes requêtes ne sont plus nécessaires à cette opération.
![La nouvelle requête lit quatre paires](transformer_paire_ajoutee_fr.svg)
Supposons que la nouvelle requête vaille 1, la nouvelle clé ln(4) et la nouvelle valeur 9. Les contributions avant normalisation valent 1, 3, 2 et 4. Le cache sert à retrouver les vecteurs. Les poids sont recalculés pour la nouvelle requête.
## Le piège de la dernière paire
Calculez la quatrième sortie. Quelle valeur obtiendrait un programme oubliant la nouvelle paire ?
**Corrigé.** Le numérateur vaut 44 + 4 × 9 = 80 et la somme des contributions vaut 10. On obtient 8. Sans la nouvelle paire on retrouverait 22/3. Le deuxième notebook compare les deux méthodes à un recalcul complet.
[Shazeer · Décodage multi-requêtes](https://arxiv.org/abs/1911.02150)

# Deux requêtes pour cinq clés
Un programme traite deux nouveaux jetons ensemble après trois jetons déjà en cache. Les deux lignes du calcul ont les positions absolues 4 et 5. Un masque triangulaire construit à partir des seuls numéros de ligne 1 et 2 serait décalé.
## Écrire les positions avant le tableau
Numérotons les clés de 1 à 5. Pour chaque ligne, gardons toutes les clés dont la position ne dépasse pas celle de la requête. La première ligne peut ainsi lire quatre clés, la seconde cinq.
![Deux lignes, cinq clés et trois positions déjà traitées](transformer_masque_suffixe_fr.svg)
Avec des longueurs de séquences différentes dans un même lot, il faut encore exclure les cases de remplissage. Si des positions ont été retirées, il faut suivre les positions réelles. Un numéro de case mémoire ne suffit pas pour déterminer l’ordre temporel.
## Un test qui détecte le décalage
Prenez cinq valeurs 2, 4, 6, 8 et 10 et des scores tous égaux. Calculez les deux sorties attendues puis celles du masque mal aligné.
**Corrigé.** Les moyennes des quatre et cinq premières valeurs donnent 5 et 6. Avec les seules positions 1 puis 1 et 2, le résultat serait 2 et 3. Comparer les tailles de matrices ne détecterait pas cette erreur.
[Vaswani et coll. · Transformer](https://arxiv.org/abs/1706.03762)

# Vérifier le cache avant de mesurer sa vitesse
Un cache correct doit reproduire, à la précision du calcul près, la sortie obtenue en relisant le préfixe complet. Pour isoler le mécanisme, imposez la même suite de jetons aux deux calculs. Évitez de tirer indépendamment le mot suivant.
## Une expérience en trois temps
Calculez d’abord toutes les sorties avec le masque causal. Recommencez position après position en conservant les clés et les valeurs. Comparez les sorties correspondantes avant tout échantillonnage.
Dans le deuxième notebook, modifiez la clé d’un jeton futur. Les sorties antérieures doivent rester inchangées. Inversez ensuite deux valeurs anciennes sans déplacer les clés correspondantes. Le résultat peut changer, même si les dimensions sont toujours correctes.
## Quand repartir de zéro ?
Le texte affiché semble identique dans deux requêtes. Le modèle a pourtant changé de paramètres, ou bien un message initial a été inséré. Peut-on reprendre directement le cache de la première ?
**Corrigé.** Il faut vérifier les jetons exacts du préfixe, la version du modèle, les positions et les paramètres de calcul. Une modification en amont peut affecter toutes les couches suivantes. En cas de doute, reconstruire le contexte concerné.
## Une comparaison numérique raisonnable
Choisissez une tolérance adaptée à la précision et comparez la plus grande différence absolue. Un écart minuscule peut changer un choix entre deux scores presque égaux. Une suite de mots différente ne localise donc pas à elle seule une erreur dans le cache.
[Shazeer · Décodage multi-requêtes](https://arxiv.org/abs/1911.02150)
