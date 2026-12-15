# Apprendre à construire et à évaluer une IA

Les exercices et les mesures sont fictifs. Ouvrez le notebook associé à chaque chapitre avec un noyau Python 3.9 ou ultérieur. Les cellules utilisent la bibliothèque standard. Avant le calcul, notez votre prédiction. Modifiez une hypothèse puis défendez votre réponse.

## Construire son premier réseau de neurones

[Notebook du chapitre](tp_neurone_et_apprentissage_fr.ipynb)

### Du capteur au premier neurone

Une liaison fonctionne à 80 % de sa capacité. Sa file est remplie à 30 %. Lequel de ces deux signaux pèsera le plus dans une alerte si la file reçoit un poids quatre fois plus grand ? Notez votre intuition avant de calculer.

Charge pondérée = 0,4 · File pondérée = 0,6 · Score avec biais = 0,1

### Construire le score

Écrivons les deux proportions entre 0 et 1. Le neurone multiplie la charge par 0,5 et la file par 2, additionne les contributions, puis ajoute un terme constant appelé biais. Pour un biais de −0,9, le score vaut 0,5 × 0,8 + 2 × 0,3 − 0,9 = 0,1.

La file apporte 0,6 et la charge 0,4. Une petite valeur peut peser lourd. Le biais déplace le seuil sans changer les deux poids. Déclenchons une alerte si le score est strictement positif.

### À vous de vérifier

À charge inchangée, pour quel remplissage de la file le score devient-il nul ?

Corrigé. Il faut résoudre 0,4 + 2 × file − 0,9 = 0. Le seuil vaut 0,25. À 25 % exactement, la règle choisie garde le silence. Le score n’est pas encore une probabilité.

### Pour aller plus loin

Passez la charge à 60 %. Retrouvez le nouveau seuil et vérifiez-le de part et d’autre.

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

### Ce qu’ajoute une activation

Deux capteurs livrent le même score en valeur absolue, mais avec des signes opposés. Faut-il conserver les deux signaux ? Le choix dépend du rôle du neurone dans le calcul.

Entrée −2 = 0 · Entrée −1 = 0 · Entrée 0 = 0 · Entrée 1 = 1 · Entrée 2 = 2

### Redresser un signal

La fonction de rectification linéaire, abrégée ReLU, conserve un score positif et remplace un score négatif par zéro. Sa formule est max(0, score). Le graphique montre les sorties pour cinq entrées.

Empiler des opérations affines sans activation revient à une seule opération affine. Par exemple, doubler x, ajouter 1, puis tripler le tout donne 6x + 3. La rectification introduit une cassure qui permet de construire des formes plus riches.

### À vous de vérifier

Comment conserver aussi la taille des écarts négatifs avec un deuxième neurone ?

Corrigé. Appliquez la même fonction à −x. Pour x = −2, les deux sorties sont 0 et 2. Leur somme vaut 2. En général, max(0, x) + max(0, −x) vaut la valeur absolue de x.

### Pour aller plus loin

Remplacez la somme par une différence. Quelle fonction de x retrouvez-vous ?

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

### Fabriquer une couche cachée

Deux liaisons annoncent chacune 0 ou 1. On veut signaler un désaccord entre elles. Une alarme doit donc apparaître pour (0, 1) et (1, 0), puis disparaître lorsque les deux états coïncident. C’est le « ou exclusif » de la page 72.

Liaison A = 1 · Liaison B = 0 · ReLU(A − B) = 1 · ReLU(B − A) = 0 · Désaccord = 1

### Lire le réseau de gauche à droite

La première unité calcule max(0, A − B). La seconde calcule max(0, B − A). La sortie additionne les deux résultats. Pour (1, 0), le premier chemin transmet 1 et l’autre 0. Pour (0, 1), les deux chemins échangent leurs rôles.

À l’entrée (1, 1), chaque différence est nulle. Un simple seuil sur la somme A + B échouerait, car il faudrait accepter la somme 1 et refuser à la fois 0 et 2.

### À vous de vérifier

Que mesure le même réseau si les deux capteurs donnent maintenant 0,8 et 0,3 ?

Corrigé. Les sorties cachées deviennent 0,5 et 0. Leur somme vaut 0,5. Sur des valeurs continues, le réseau mesure la distance absolue entre les signaux. Les poids sont encore choisis à la main.

### Pour aller plus loin

Parcourez les quatre couples binaires, puis échangez les deux liaisons. La sortie doit rester identique.

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

### Du désaccord à la perte

La couche cachée donne un désaccord d égal à 0 ou 1. On lui ajoute une sortie ajustable, de score z = w × d + b. Comment pénaliser une prévision qui se trompe avec assurance ?

p = 0,1 = 2,3 · p = 0,5 = 0,6931 · p = 0,9 = 0,1054

### Transformer le score en prévision

La sigmoïde transforme z en p = 1 / (1 + exp(−z)). Pour z = 0, p vaut 0,5. Quand z augmente, p s’approche de 1. Cette transformation seule ne garantit pas la calibration sur le terrain.

Si la cible vaut 1, la perte logarithmique vaut −ln(p). Pour une cible nulle, elle vaut −ln(1 − p). Le graphique utilise une cible de 1 et le logarithme naturel. La page 93 utilisait la base 2. Le changement de base multiplie toutes les pertes par une même constante.

### À vous de vérifier

Pour p = 0,9, comparez les pertes selon que le désaccord est présent ou absent.

Corrigé. La perte vaut environ 0,105 si la cible vaut 1 et 2,303 si elle vaut 0. Une forte assurance rend une erreur particulièrement coûteuse. Une estimation proche de 0,5 donne environ 0,693 dans les deux cas.

### Pour aller plus loin

Inversez la cible du graphique. Expliquez la symétrie des trois valeurs.

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

### Dans quel sens déplacer le poids ?

Un désaccord est présent. La cible vaut 1 et d vaut 1. Au départ, le poids w et le biais b sont nuls. La probabilité prévue vaut donc 0,5. Avant toute dérivation, dites si le poids doit augmenter ou diminuer.

Prévision p = 0,5 · Dérivée en z = -0,5 · Dérivée en w = -0,5

### Remonter la chaîne

Pour la cible 1, la perte vaut −ln(p). Sa dérivée par rapport à p vaut −1 / p. La dérivée de la sigmoïde vaut p × (1 − p). Leur produit vaut p − 1. Enfin, la dérivée de z = w × d + b par rapport à w vaut d.

À notre point de départ, le gradient du poids vaut (0,5 − 1) × 1 = −0,5. Avec un pas de 0,4, la mise à jour donne 0 − 0,4 × (−0,5) = 0,2. Pour isoler son effet, gardons ici le biais fixé.

### À vous de vérifier

Que change une observation où d vaut 0 et la cible vaut 0 ?

Corrigé. Pour les deux cibles, la dérivée en z vaut p moins la cible. La multiplication par d annule le gradient du poids lorsque d vaut 0. Le gradient du biais reste égal à p moins la cible. Cette observation peut encore déplacer le biais.

### Pour aller plus loin

Comparez le gradient calculé à la pente mesurée autour de zéro avec deux valeurs très proches.

[Baydin et coll. · Différentiation automatique](https://jmlr.org/papers/v18/17-468.html)

### Construire un moteur de dérivation miniature

Un poids w apparaît deux fois dans la formule w × w + w. Quand le poids change, chaque apparition contribue à la variation. Comment un programme peut-il conserver cette information en même temps que le résultat ?

Poids w = 3 · Carré du poids = 9 · Carré plus poids = 12

### Transporter une paire de nombres

Associons à chaque quantité sa valeur et sa dérivée par rapport à w. Pour w = 3, la paire initiale est (3, 1). Une constante comme 5 porterait la paire (5, 0). L’addition additionne les deux coordonnées séparément.

Pour multiplier deux valeurs u et v, la dérivée du produit vaut u′v + uv′. Le carré donne donc (9, 6), puis l’addition finale (12, 7). Le dessin montre les valeurs calculées. Le notebook transporte aussi les dérivées.

### À vous de vérifier

Que donne le programme pour w = −2 ? Vérifiez avec la dérivée de la formule entière.

Corrigé. Le carré vaut 4 et sa dérivée −4. Le résultat vaut 2 et sa dérivée −3, comme le confirme 2w + 1. Oublier un des deux chemins du produit fausserait le résultat.

### Pour aller plus loin

Modifiez le calcul pour obtenir 5w² + w. Cette méthode suit une direction en avant. La rétropropagation parcourt les dépendances en sens inverse à partir de la perte.

[Baydin et coll. · Différentiation automatique](https://jmlr.org/papers/v18/17-468.html)

### Apprendre sur les quatre cas

Le réseau connaît déjà la distance entre deux états. Il lui reste à apprendre le poids de sortie et le biais. Entraînons-les sur les quatre couples binaires, chacun présenté une fois par tour.

0 = 0,6931 · 1 = 0,6345 · 5 = 0,4825 · 20 = 0,2351 · 80 = 0,0668

### Une mise à jour commune

Pour chaque couple, calculez le désaccord d, la probabilité p et l’écart p − cible. Faites la moyenne des écarts pour le biais et la moyenne des produits par d pour le poids. Les deux paramètres sont mis à jour ensemble avec un pas de 1.

À l’origine, les deux accords donnent chacun un écart de +0,5 et les deux désaccords −0,5. La moyenne est nulle. Seuls les désaccords contribuent au poids. Son gradient moyen est −0,25. Le graphique suit la perte moyenne après les nombres de tours indiqués.

### À vous de vérifier

Après un seul tour, quelle probabilité le réseau attribue-t-il aux désaccords ? Et aux accords ?

Corrigé. Le poids passe à 0,25 et le biais reste nul. La sigmoïde de 0,25 vaut environ 0,562. Pour les accords, la probabilité reste à 0,5. Les quatre entrées suffisent à vérifier la table logique, sans prouver une généralisation à des capteurs réels.

### Pour aller plus loin

Changez le pas et le nombre de tours. Cherchez une configuration où la décision est correcte alors que la perte diminue encore.

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

### Le réseau résiste-t-il à un changement d’unité ?

Les capteurs de la page 119 donnent maintenant 0,60 et 0,55. Le réseau attend des fractions. Une nouvelle interface envoie les mêmes mesures en pourcentage, soit 60 et 55. La décision devrait-elle changer ?

Fractions = 0,05 · Pourcentages bruts = 5 · Après conversion = 0,05

### Tester une propriété du système

Pour isoler la chaîne de mesure, utilisons un seuil explicite. L’alarme se déclenche si la distance entre les deux entrées dépasse 0,20. Avec les fractions, la distance vaut 0,05. Avec les pourcentages bruts, elle vaut 5. La barre représente la distance numérique fournie au comparateur.

La conversion préalable par division par 100 restaure la décision initiale. Un test de cohérence peut comparer directement deux représentations physiques d’une même observation, sans attendre une étiquette de panne.

### À vous de vérifier

Un collègue propose de convertir automatiquement toute valeur supérieure à 1. Quel cas contredit cette règle ?

Corrigé. Une valeur de 0,5 peut désigner 50 % ou 0,5 %. Le nombre seul ne lève pas l’ambiguïté. Exigez une unité déclarée, convertissez une seule fois et vérifiez le domaine obtenu.

### Pour aller plus loin

Ajoutez un test qui échange les deux capteurs et un test qui refuse une unité absente. Ces contrôles complètent les exemples d’apprentissage.

[V. J. Reddi · Machine Learning Systems, TinyTorch](https://mlsysbook.ai/tinytorch/resources.html)

## Comprendre les mécanismes du raisonnement artificiel

[Notebook du chapitre](tp_raisonnement_et_verification_fr.ipynb)

### Pourquoi le mot le plus probable peut être faux

Une fiche indique « délai mesuré : 20 ms ». Après le nombre 20, un générateur fictif hésite entre trois unités. Il privilégie l’unité « seconde », alors que le document indique la milliseconde. Quelle information manque à la décision ?

seconde = 60 · milliseconde = 30 · minute = 10

### Séparer probabilité et fidélité

Donnons aux trois suites les poids 6, 3 et 1. Diviser par leur somme donne 60 %, 30 % et 10 %. Un décodage qui retient systématiquement le maximum choisit « seconde ». Un tirage proportionnel peut choisir une autre unité, sans consulter davantage le document.

Les barres expriment ces probabilités en pourcentage. Dans un modèle de langage, la distribution dépend du contexte et porte sur des unités de texte appelées jetons. Un mot peut contenir plusieurs jetons. L’exemple isole le dernier choix.

### À vous de vérifier

Quel facteur d’erreur introduit la réponse « 20 secondes » ? Comment vérifier automatiquement cette réponse ?

Corrigé. Vingt secondes valent 20 000 ms, soit mille fois la durée de la fiche. Extrayez la valeur et l’unité, convertissez-les dans une unité commune, puis comparez au champ d’origine. La probabilité du jeton ne suffit pas à ce contrôle.

### Pour aller plus loin

Modifiez les poids jusqu’à rendre la milliseconde majoritaire. Expliquez pourquoi ce réglage ne garantit rien sur la fiche suivante.

[S. Raschka · Build a Reasoning Model (From Scratch)](https://www.sebastianraschka.com/reasoning-from-scratch/)

### Le meilleur premier choix peut fermer une piste

Deux réponses commencent par des chemins différents. Le générateur choisit A avec une probabilité de 0,6 et B avec une probabilité de 0,4. Une fois sur A, deux fins sont équiprobables. Sur B, les deux fins ont pour probabilités 0,9 et 0,1.

A puis 1 = 0,3 · A puis 2 = 0,3 · B puis 1 = 0,36 · B puis 2 = 0,04

### Multiplier le long d’un chemin

La probabilité d’un chemin complet est celle de son début multipliée par la probabilité de sa fin sachant ce début. A fournit donc deux réponses à 0,30 chacune. B donne une réponse à 0,36 et une à 0,04.

Garder les deux pistes jusqu’à la seconde étape permet de retrouver la réponse à 0,36. La décision locale qui ne conserve que A l’élimine dès le départ. Ce petit arbre illustre le prix d’une recherche plus large.

### À vous de vérifier

À partir de quelle probabilité de la première fin de B ce chemin dépasse-t-il chacun des chemins A ?

Corrigé. Il faut que 0,4 × p dépasse 0,30, soit p supérieur à 0,75. À égalité, les trois meilleurs chemins ont la même probabilité. Rien dans ce calcul n’établit que leur contenu est exact.

### Pour aller plus loin

Faites varier p en conservant une somme de 1 pour les deux fins. Comptez les chemins évalués lorsque vous gardez une puis deux pistes.

[S. Raschka · Build a Reasoning Model (From Scratch)](https://www.sebastianraschka.com/reasoning-from-scratch/)

### Combien de tentatives faut-il générer ?

Une tentative réussit avec une probabilité de 0,4. Supposons que chaque essai soit indépendant et qu’un vérificateur parfait repère toute bonne réponse. Combien gagne-t-on en donnant au générateur plusieurs chances ?

1 essai = 40 · 2 essais = 64 · 4 essais = 87,04 · 8 essais = 98,32

### Compter les échecs communs

La probabilité de rater un essai vaut 0,6. Rater les quatre demande quatre échecs simultanés. Leur probabilité vaut 0,6 × 0,6 × 0,6 × 0,6 = 0,1296. Le graphique indique en pourcentage la chance d’avoir au moins une bonne réponse.

À quatre essais, cette chance vaut 87,04 %. Elle décrit ce que pourrait atteindre une sélection parfaite. Si le vérificateur choisit parfois la mauvaise réponse, le taux de succès effectivement obtenu peut être inférieur.

### À vous de vérifier

Que vaut cette probabilité avec huit copies strictement identiques du premier essai ?

Corrigé. Elle reste à 40 %. Les copies échouent ou réussissent ensemble. Compter huit réponses ne prouve pas qu’on dispose de huit tentatives indépendantes.

### Pour aller plus loin

Comparez le gain entre un et deux essais puis entre sept et huit. Évaluez ce que coûte la dernière tentative pour un service à échéance fixe.

[S. Raschka · Build a Reasoning Model (From Scratch)](https://www.sebastianraschka.com/reasoning-from-scratch/)

### Voter après avoir compris les unités

Cinq propositions annoncent une durée. Trois écrivent « 20 ms », « 0,02 s » et « 20 000 microsecondes ». Les deux autres écrivent « 2 ms ». Un vote sur les chaînes de caractères choisirait-il la bonne durée ?

20 ms brut = 1 · 2 ms brut = 2 · 20 ms converti = 3 · 2 ms converti = 2

### Définir l’accord avant de compter

Les trois écritures de 20 ms diffèrent. Sans conversion, la seule formulation répétée est 2 ms. Après conversion en microsecondes, on trouve trois votes à 20 000 et deux à 2 000. La réponse la plus fréquente change.

L’autocohérence consiste à agréger les réponses finales de plusieurs tentatives. Il faut définir à l’avance quelles réponses sont équivalentes. Une tolérance excessive peut confondre deux valeurs qui conduisent à des décisions différentes.

### À vous de vérifier

Un relevé indépendant donne 2 ms. Quelle conclusion tirer du vote après conversion ?

Corrigé. Trois propositions convergent vers la même erreur. Le vote identifie un accord interne, tandis que le relevé permet de juger la fidélité à la mesure. Conservez la référence et signalez le désaccord.

### Pour aller plus loin

Ajoutez une proposition sans unité. Faites-la apparaître dans un compteur de réponses inexploitables au lieu de choisir silencieusement une unité.

[Wang et coll. · Autocohérence par échantillonnage](https://arxiv.org/abs/2203.11171)

### Donner une preuve au vérificateur

Une application doit choisir une route de S à T. Les seuls arcs autorisés sont S vers A en 3 ms, A vers T en 5 ms, S vers B en 2 ms et B vers T en 9 ms. Une réponse propose 6 ms. Que faut-il demander en plus du nombre ?

Via A en ms = 8 · Via B en ms = 11 · Optimum en ms = 8

### Vérifier la faisabilité puis l’optimalité

Exigez la liste des sommets. Contrôlez les extrémités, puis l’existence de chaque arc orienté. Recalculez la somme des délais. S, A, T donne 8 ms. S, B, T donne 11 ms. Aucun arc direct S vers T ne figure dans les données.

Une route peut être valide sans être la plus rapide. Ici, énumérer les deux possibilités suffit pour certifier le minimum. Sur un grand graphe à poids positifs, un algorithme indépendant de plus court chemin peut servir de référence.

### À vous de vérifier

Comment classer une réponse annonçant 8 ms par B ? Et une réponse annonçant 11 ms par B ?

Corrigé. La première associe la valeur optimale à la mauvaise route. La seconde fournit un certificat de faisabilité cohérent mais manque l’optimum. Un test limité au nombre 8 accepterait à tort la première.

### Pour aller plus loin

Changez le délai de B vers T à 4 ms. Vérifiez que le meilleur chemin change sans modifier la règle de contrôle.

[Cobbe et coll. · Vérification de solutions mathématiques](https://arxiv.org/abs/2110.14168)

### Sélectionner la meilleure réponse recevable

Quatre candidats annoncent des chemins et des délais. Le premier invente un raccourci, le deuxième additionne mal des arcs existants, les deux derniers présentent les routes correctes de la page 129. Comment décider sans récompenser le chiffre le plus séduisant ?

Propositions = 4 · Chemins existants = 3 · Sommes justes = 2 · Choix final = 1

### Séparer le filtre du classement

Le premier filtre conserve les chemins dont tous les arcs existent et dont les extrémités conviennent. Le deuxième compare le délai annoncé à la somme recalculée. Parmi les survivants, le système retient le plus faible délai vérifié.

Les effectifs passent de quatre à trois, puis à deux et enfin à un. Le candidat retenu fournit S, A, T et 8 ms. Il est optimal ici parce que la liste couvre tous les chemins possibles. Dans le cas général, on garantit seulement le meilleur candidat admissible de la liste.

### À vous de vérifier

Que faire si aucun candidat ne passe les contrôles ?

Corrigé. Renvoyez explicitement une absence de solution vérifiée. Un échec de génération ne prouve pas l’absence de route dans le réseau. Confiez si nécessaire la demande à un calculateur déterministe.

### Pour aller plus loin

Retirez la proposition correcte de 8 ms. Le filtre accepte toujours 11 ms. Quel test supplémentaire établirait que ce choix peut être amélioré ?

[Cobbe et coll. · Vérification de solutions mathématiques](https://arxiv.org/abs/2110.14168)

### Une récompense peut encourager une erreur

Un programme apprend à proposer des routes. On lui donne un point si le délai annoncé est inférieur à 9 ms. Il annonce 1 ms pour une liaison qui n’existe pas. Quelle partie de la consigne a-t-il réellement satisfaite ?

Score naïf = 3 · Score contrôlé = 1 · Faux succès = 2

### Évaluer la règle qui évalue

Reprenons les quatre propositions de la page 130. Les délais annoncés sont 1, 8, 11 et 8 ms. Le critère naïf récompense trois candidats. Une fois la route et le calcul vérifiés, seul le dernier mérite le point. Les barres comptent les récompenses et les faux succès.

Dans un apprentissage par renforcement, la récompense influence les actions favorisées lors des mises à jour. Le notebook teste la définition du signal avant tout entraînement. Il ne simule pas l’apprentissage d’un grand modèle.

### À vous de vérifier

Un candidat annonce le bon chemin avec une unité inconnue. La règle doit-elle lui donner un point ?

Corrigé. Aucune comparaison à une limite en millisecondes n’est justifiée sans conversion fiable. Demandez l’unité ou déclarez la proposition non vérifiable. Séparez ces cas des routes dont le délai dépasse réellement la limite.

### Pour aller plus loin

Construisez un jeu de contre-exemples gardé à part. Rejouez-le après chaque changement de la récompense pour repérer les nouveaux faux succès.

[S. Raschka · Build a Reasoning Model (From Scratch)](https://www.sebastianraschka.com/reasoning-from-scratch/)

### Que transmet un modèle enseignant ?

Un modèle enseignant attribue les probabilités 0,7, 0,2 et 0,1 à trois routes. Un élève pourrait apprendre seulement que la première gagne. Que perdrait-il en ignorant les deux autres valeurs ?

Route A = 70 · Route B = 20 · Route C = 10

### Transmettre une distribution

Les barres expriment en pourcentage les préférences de l’enseignant. Elles indiquent aussi que la route B reçoit deux fois plus de masse que C. Le premier élève prévoit (0,7, 0,2, 0,1). Le second prévoit (0,7, 0,1, 0,2). Tous deux font le même premier choix.

Pour comparer les distributions, multipliez chaque probabilité enseignante par l’opposé du logarithme en base 2 de la probabilité élève correspondante. Additionnez ces trois coûts. Cette entropie croisée prolonge le calcul binaire de la page 93.

### À vous de vérifier

Quel surcoût entraîne la permutation des deux dernières probabilités ?

Corrigé. La route B coûte un bit supplémentaire lorsqu’elle se produit. La route C économise un bit. Pondéré par les fréquences de l’enseignant, le bilan vaut 0,2 − 0,1 = 0,1 bit par exemple.

### Pour aller plus loin

Cette forme de distillation mesure l’accord avec l’enseignant. Pour détecter une erreur transmise, confrontez aussi l’élève à des résultats indépendants et à des cas inédits.

[Hinton, Vinyals et Dean · Distillation des connaissances](https://arxiv.org/abs/1503.02531)

## Apprendre à vérifier et à contredire une IA

[Notebook du chapitre](tp_audit_des_reponses_ia_fr.ipynb)

### Auditer une réponse, affirmation par affirmation

Une IA fictive écrit : « Le lien offre 100 Mbit/s, il a reçu 90 Mbit/s et aucune perte n’a eu lieu. » Le journal indique une capacité de 100 Mbit/s, 90 Mbit/s offerts et 84 Mbit/s reçus. Il ne contient aucun compteur de pertes.

Confirmée = 1 · Contredite = 1 · Non établie = 1

### Attribuer un statut à chaque phrase

La capacité correspond à la fiche. Le débit reçu annoncé contredit la mesure. L’absence de perte reste indéterminée. Les trois barres comptent les affirmations de chaque catégorie. Un mégabit par seconde, noté Mbit/s, représente ici un million de bits par seconde.

La différence de 6 Mbit/s entre charge offerte et débit reçu ne constitue pas un compteur de paquets perdus. Il faudrait vérifier les fenêtres d’observation, les files d’attente et les périmètres de mesure.

### À vous de vérifier

Réécrivez la phrase avec les seuls faits établis. Quel relevé demanderiez-vous pour traiter la dernière affirmation ?

Corrigé. Le lien de capacité 100 Mbit/s a reçu 84 Mbit/s pour 90 Mbit/s offerts sur la fenêtre étudiée. Pour conclure sur les pertes, il faut rapprocher les identifiants des paquets émis et reçus en tenant compte des arrivées tardives.

### Pour aller plus loin

Retirez le champ du débit reçu et refaites le classement. Une contradiction devient une absence de preuve. Ce changement doit rester visible.

[J. M. Le Baut · L’école face à l’IA](https://esf-scienceshumaines.fr/education/531-l-ecole-face-a-l-ia.html)

### Trouver le facteur huit avant de coder

Un assistant affirme qu’un fichier de 30 mégaoctets traverse une liaison de 12 mégabits par seconde en 2,5 secondes. Le quotient semble correct. Quelle unité disparaît à tort ?

Taille en Mo = 30 · Taille en Mbit = 240 · Durée en s = 20

### Rendre les dimensions visibles

Dans cette fiche, un mégaoctet (Mo) vaut un million d’octets. Un octet vaut huit bits. Les 30 Mo représentent donc 240 mégabits (Mbit). En divisant des mégabits par des mégabits par seconde, on obtient des secondes.

Au débit utile constant de 12 Mbit/s, la durée de transfert vaut 240 / 12 = 20 s. Le calcul de 2,5 s aurait convenu pour un fichier de 30 Mbit. Aucun temps de connexion ni de retransmission n’est inclus.

### À vous de vérifier

Que devient la durée si 12 Mbit/s est la capacité brute et que les données utiles en occupent seulement 80 % ?

Corrigé. Le débit utile supposé est 0,8 × 12 = 9,6 Mbit/s. La durée passe à 25 s. Cette estimation sous hypothèse se distingue d’un chronométrage réel.

### Pour aller plus loin

Doublez la taille puis le débit. Le temps doit revenir à sa valeur initiale. Vérifiez aussi qu’un débit nul ne donne jamais une durée nulle.

[F. Boyer · Les outils pour enseigner avec l’IA](https://www.editions-ellipses.fr/fr/accueil/17301-les-outils-pour-enseigner-avec-l-ia-guide-pratique-9782340118669.html)

### Une citation existe, mais que prouve-t-elle ?

Une réponse associe « toutes les requêtes ont abouti en moins de 50 ms » à une fiche qui indique seulement une médiane de 38 ms. La référence est authentique dans ce scénario. La conclusion en découle-t-elle ?

Série A = 0 · Série B = 2

### Construire deux mondes compatibles

Considérez les cinq délais 20, 30, 38, 40 et 45 ms. Remplacez ensuite les deux derniers par 80 et 120 ms. Les deux séries ordonnées ont pour troisième valeur 38 ms. Les barres donnent le nombre de requêtes dépassant 50 ms.

La première série respecte la limite pour toutes les requêtes, la seconde en laisse deux au-delà. Une seule série compatible qui contredit l’affirmation suffit à invalider la déduction. Ces séries fictives ne décrivent pas les données du projet cité page 82.

### À vous de vérifier

Quelle information minimale permettrait d’affirmer que toutes les requêtes de ce lot sont strictement sous 50 ms ?

Corrigé. Le maximum du lot doit être strictement inférieur à 50 ms. Un comptage exhaustif des valeurs supérieures ou égales à 50 ms donnant zéro convient aussi. Un maximum sur un sous-échantillon ne suffit pas.

### Pour aller plus loin

Introduisez exactement 50 ms. Comparez les phrases « moins de 50 » et « au plus 50 ». Une seule accepte l’égalité.

[J. A. Bowen et C. E. Watson · Teaching with AI, 2e édition](https://www.press.jhu.edu/books/title/54122/teaching-ai)

### Le modèle a-t-il vu le futur ?

Un rapport attribue un gain spectaculaire à une variable nommée « charge des cinq dernières minutes ». La prévision est demandée à 10 h. Trois mesures portent les heures 9 h 57, 9 h 59 et 10 h. Elles arrivent à 9 h 58, 10 h 02 et 10 h 01.

Datées au plus tard à 10 h = 3 · Disponibles à 10 h = 1

### Rejouer la décision

Le nom de la colonne ne suffit pas. Pour chaque ligne, comparez l’heure de réception à l’instant où la prévision devait être produite. Les trois mesures sont datées de 10 h ou avant, mais une seule était effectivement disponible.

Si leurs charges valent 20, 80 et 90 %, la moyenne rétrospective vaut environ 63,3 %. La seule observation accessible vaut 20 %. Une moyenne partielle peut elle-même être trompeuse. Affichez son effectif.

### À vous de vérifier

À 10 h 01, combien de mesures sont disponibles en incluant les arrivées à cet instant ? Quelle moyenne obtient-on ?

Corrigé. Les première et troisième mesures sont présentes. La moyenne vaut (20 + 90) / 2 = 55 %. La deuxième manque encore, malgré un horodatage antérieur.

### Pour aller plus loin

Relisez la page 111. Construisez le même calcul avec une heure de décision différente et consignez la règle choisie pour les fenêtres incomplètes.

[J. M. Le Baut · L’école face à l’IA](https://esf-scienceshumaines.fr/education/531-l-ecole-face-a-l-ia.html)

### Chercher le plus petit contre-exemple

Une IA propose de toujours prendre le premier lien le plus rapide pour atteindre une destination. Elle teste quelques lignes droites et conclut que la règle fonctionne. Comment dessiner un réseau assez petit pour la mettre en défaut ?

Via A = 11 · Via B = 5

### Comparer des chemins complets

Partons de S. On rejoint A en 1 ms et B en 3 ms. De A à la destination T, il faut encore 10 ms. De B à T, il suffit de 2 ms. Il n’existe pas d’autre arc. Les délais sont fixes, positifs et s’additionnent.

La règle locale choisit A. Elle dépense 11 ms au total. La route par B demande 5 ms, malgré un départ plus coûteux. L’affirmation universelle est réfutée par ce seul réseau.

### À vous de vérifier

En gardant les trois autres délais inchangés, quelle valeur maximale autoriser sur A vers T pour que le choix local reste optimal, égalité comprise ?

Corrigé. On exige 1 + x inférieur ou égal à 3 + 2. Le seuil vaut 4 ms. Au-delà, B gagne. À 4 ms exactement, les deux routes sont optimales. Un test robuste accepte les deux chemins si son objectif porte seulement sur le délai.

### Pour aller plus loin

Faites varier x entre 1 et 10. Cherchez la première valeur entière qui provoque une erreur et conservez ce cas comme test de régression.

[Cobbe et coll. · Vérification de solutions mathématiques](https://arxiv.org/abs/2110.14168)

### Corriger une réponse sans cacher les lacunes

Une IA conclut que la nouvelle politique « réduit les pertes de 50 % grâce au changement de route ». Avant le changement, on compte 20 pertes sur 1 000 envois. Après, on compte 10 pertes sur 500. La charge et les périodes diffèrent.

Avant en % = 2 · Après en % = 2

### Reconstituer la comparaison

Le nombre brut de pertes a bien diminué de moitié. Le nombre d’envois aussi. Le taux passe de 20 / 1 000 à 10 / 500, soit de 2 % à 2 %. La diminution du nombre brut ne démontre aucune baisse du taux.

Même si le taux avait changé, cette comparaison seule ne séparerait pas l’effet de la route des variations de charge. La page 80 montre comment introduire un site témoin sous des hypothèses explicites.

### À vous de vérifier

Rédigez une réponse de deux phrases. La première doit donner le résultat vérifiable, la seconde indiquer l’observation qui manque.

Corrigé. « Nous avons observé 2 % de pertes sur chacune des deux périodes, pour 1 000 puis 500 envois. Pour estimer l’effet de la route, il faut comparer les configurations sur des trafics comparables avec les mêmes règles de comptage. »

### Pour aller plus loin

Refaites l’exercice avec cinq pertes après le changement. Un taux observé peut baisser sans que la cause soit établie.

[J. A. Bowen et C. E. Watson · Teaching with AI, 2e édition](https://www.press.jhu.edu/books/title/54122/teaching-ai)

## Mesurer le coût réel de l’intelligence artificielle

[Notebook du chapitre](tp_cout_du_calcul_ia_fr.ipynb)

### Les poids tiennent-ils en mémoire ?

Un modèle contient un milliard de paramètres. Un appareil réserve 1,2 gigaoctet à l’application. Une annonce affirme que le modèle tient sur cet appareil dès que les poids sont codés sur huit bits. Quelle partie du calcul pouvez-vous confirmer ?

32 bits = 4 · 16 bits = 2 · 8 bits = 1 · 4 bits = 0,5

### Calculer un minimum en gigaoctets

Multipliez le nombre de paramètres par les bits de chaque représentation et divisez par huit pour obtenir les octets. Un gigaoctet (Go) contient ici un milliard d’octets. Les barres représentent uniquement les poids, supposés parfaitement compactés.

À huit bits, il faut 1 Go pour les poids. Il reste 0,2 Go pour le reste du calcul. Les activations, les tampons, les paramètres de quantification et les données de contexte occupent aussi de la mémoire.

### À vous de vérifier

Si les autres besoins atteignent 0,35 Go, quelles représentations du graphique respectent la limite, en supposant ce supplément constant ?

Corrigé. À huit bits, le total vaut 1,35 Go. À quatre bits, il vaut 0,85 Go. Seul ce dernier passe dans le budget proposé. Il reste à tester la précision et la prise en charge du format par le matériel.

### Pour aller plus loin

Reprenez le calcul en gibioctets. Un gibioctet contient 1 073 741 824 octets. Gardez une unité commune pour le modèle et la limite.

[Vijay Janapa Reddi · Machine Learning Systems](https://mlsysbook.ai/)

### Combien d’opérations pour une couche ?

Une couche dense reçoit 128 mesures et produit 64 sorties. Chaque sortie multiplie les 128 entrées par ses propres poids, additionne les produits puis ajoute un biais. Quelle quantité de calcul faut-il pour une observation ?

Multiplications = 8192 · Additions avec biais = 8192

### Énoncer la convention de comptage

Chaque sortie demande 128 multiplications, 127 additions pour la somme et une addition pour le biais. Sur 64 sorties, on compte donc 8 192 multiplications et autant d’additions. Une instruction matérielle peut fusionner une multiplication et une addition.

Si l’on compte séparément les deux opérations arithmétiques, le total vaut 16 384. Le calcul exclut les activations, les transferts et les opérations de contrôle. Ce total ne donne pas une durée sans connaître la machine et son utilisation.

### À vous de vérifier

Combien faut-il de paramètres, biais inclus ? Que change le traitement simultané de 32 observations ?

Corrigé. Il faut 128 × 64 + 64 = 8 256 paramètres. On les réutilise pour chaque observation. Le lot représente 32 × 16 384 = 524 288 opérations avec cette convention, sans multiplier par 32 le nombre de paramètres.

### Pour aller plus loin

Doublez la largeur de sortie. Comparez les nombres d’opérations et de paramètres. Pourquoi le temps réel peut-il évoluer autrement ?

[Vijay Janapa Reddi · Machine Learning Systems](https://mlsysbook.ai/)

### Pourquoi le contexte occupe de la mémoire

Lorsqu’un modèle de langage produit une réponse, il peut conserver des vecteurs pour les jetons déjà traités. Le cache des clés et valeurs permet de les réutiliser. Que coûte ce choix si l’on double la longueur du contexte ?

512 jetons = 6 · 1 024 jetons = 12 · 2 048 jetons = 24

### Compter les vecteurs conservés

Prenons 12 couches, quatre têtes de clés et valeurs par couche et 64 composantes par tête. Chaque composante occupe deux octets. Par jeton, il faut stocker la clé et la valeur, soit 2 × 12 × 4 × 64 × 2 = 12 288 octets.

Pour une séquence de 1 024 jetons, le cache brut occupe 12 582 912 octets, soit 12 mébioctets (Mio). Un Mio vaut 1 048 576 octets. Les barres donnent les tailles en Mio. Ce calcul suppose un cache complet, sans partage ni compression.

### À vous de vérifier

Trois requêtes simultanées conservent chacune 2 048 jetons. Quelle mémoire prévoir pour leurs seuls caches ?

Corrigé. Chaque requête demande 24 Mio. Les trois caches indépendants demandent donc 72 Mio. Les poids peuvent être partagés, tandis que les historiques diffèrent.

### Pour aller plus loin

Divisez le nombre de têtes de clés et valeurs par deux. Vérifiez la réduction obtenue. La formule décrit un stockage logique avant tout surcoût d’allocation.

[Kwon et coll. · Gestion de la mémoire pendant la génération](https://arxiv.org/abs/2309.06180)

### Attendre le premier mot ou la réponse entière

Deux services produisent chacun 51 jetons. A affiche le premier après 0,2 seconde, puis un jeton toutes les 0,04 seconde. B commence après 0,8 seconde, puis produit un jeton toutes les 0,02 seconde. Lequel paraît le plus rapide ?

Début A = 0,2 · Début B = 0,8 · Fin A = 2,2 · Fin B = 1,8

### Deux chronomètres en secondes

Pour n jetons, il reste n − 1 intervalles après l’apparition du premier. Le temps total de A vaut donc 0,2 + 50 × 0,04 = 2,2 secondes. Pour B, on obtient 0,8 + 50 × 0,02 = 1,8 seconde. A commence avant B, mais B termine avant A.

Si un lecteur peut exploiter les premiers mots, le démarrage importe. Si un programme doit valider un document complet, il attend la fin. Les temps de cet exercice sont fictifs et supposent des intervalles constants.

### À vous de vérifier

Pour quelle longueur les deux services terminent-ils au même instant ?

Corrigé. A gagne 0,6 seconde au démarrage puis perd 0,02 seconde par intervalle. Il faut 30 intervalles pour annuler son avance. L’égalité survient donc au 31e jeton.

### Pour aller plus loin

Ajoutez un temps d’attente en file de 0,3 seconde à B. Retrouvez la nouvelle longueur d’égalité.

[Vijay Janapa Reddi · Machine Learning Systems](https://mlsysbook.ai/)

### Combien coûte une réponse effectivement utile ?

Sur cent questions identiques, A consomme 20 wattheures et fournit 80 réponses exactes à temps. B consomme 15 wattheures et en fournit 50. Un compteur indépendant mesure ici l’énergie de tout le lot, échecs compris. Quel dénominateur retenir ?

Par demande A = 0,2 · Par demande B = 0,15 · Par succès A = 0,25 · Par succès B = 0,3

### Rapporter l’énergie au service rendu

Par demande, les coûts fictifs sont 0,20 et 0,15 wattheure (Wh). Par réponse correcte livrée avant l’échéance, ils passent à 20 / 80 = 0,25 Wh et 15 / 50 = 0,30 Wh. Les réponses tardives ou fausses ont consommé une partie du budget.

Conservez le même ensemble de questions, la même limite de temps et le même vérificateur. Indiquez si l’énergie du réseau, du stockage et de la mise en attente est comprise dans le périmètre. La page 113 détaille la consommation au repos.

### À vous de vérifier

Combien de réponses utiles B doit-il fournir pour faire strictement mieux que A à énergie constante ?

Corrigé. On cherche 15 / n inférieur à 0,25. Il faut donc plus de 60 succès, soit au moins 61. À 60, les deux coûts sont identiques.

### Pour aller plus loin

Si le nombre de succès est nul, signalez que le coût par succès est indéfini. Le remplacer par zéro donnerait le meilleur score à un service inutilisable.

[Guibert et coll. · Mesure de l’énergie et de la précision](https://proceedings.mlr.press/v309/guibert26a)

### Réserver le calcul aux cas difficiles

Un premier passage coûte une unité de calcul par demande. Sur cent questions, il en résout 75. Un second passage ajoute quatre unités par question retraitée. Un filtre en sélectionne 20, dont 12 erreurs. Peut-on annoncer une économie sans vérifier les réponses qui changent ?

Un passage = 100 · Reprise ciblée = 180 · Reprise générale = 500

### Comptabiliser les corrections et les régressions

Un seul passage coûte 100 unités. La reprise ciblée coûte 100 + 20 × 4 = 180 unités. Refaire toutes les questions coûterait 500 unités. Il s’agit d’un modèle de coût, sans équivalence supposée avec des secondes ou des joules.

Parmi les 20 reprises, le second passage corrige neuf erreurs mais dégrade trois réponses initialement justes. Le total final est 75 + 9 − 3 = 81 succès. Compter les seules corrections aurait surestimé le gain.

### À vous de vérifier

Quel est le coût supplémentaire par succès net ? Peut-on en déduire le taux de succès de la reprise générale ?

Corrigé. Les 80 unités supplémentaires apportent six succès nets, soit environ 13,33 unités par succès gagné. On ignore ce qui se passerait sur les 80 questions non reprises. La qualité de la reprise générale reste à mesurer.

### Pour aller plus loin

Fixez le filtre sur une validation distincte. Pour comparer honnêtement les stratégies, évaluez ensuite les trois sur les mêmes demandes réservées.

[S. Raschka · Build a Reasoning Model (From Scratch)](https://www.sebastianraschka.com/reasoning-from-scratch/)

## S’autoévaluer et démontrer sa compréhension

[Notebook du chapitre](tp_autoevaluation_ia_fr.ipynb)

### Retrouver une règle sans regarder la formule

Prenez une feuille. Masquez le bas de cette page et fermez les notebooks. Deux capteurs affichent 0,7 et 0,2. Dessinez de mémoire un réseau à deux unités cachées qui mesure leur écart absolu. Expliquez chaque flèche à voix haute.

### Ce que votre dessin doit permettre de prévoir

Écrivez les deux soustractions dans des sens opposés. Indiquez où les valeurs négatives sont annulées. Avant de calculer, notez ce qui doit rester inchangé si l’on échange les capteurs. Testez aussi deux entrées égales.

Donnez-vous un point pour une construction complète et un point pour une justification valable pour tous les couples. Un exemple numérique correct ne suffit pas pour le second point. Reportez ce résultat sur la grille de la page 150.

### À résoudre sans aide

Pourquoi une seule branche ne suffit-elle pas ? Donnez un couple sur lequel elle échoue.

Capteur A = 0,7 · Capteur B = 0,2 · ReLU(A − B) = 0,5 · ReLU(B − A) = 0 · Écart = 0,5

Corrigé. La branche max(0, A − B) donne 0,5 pour le couple initial. Avec les entrées inversées, elle donne zéro. La branche inverse fournit alors 0,5. Si A est supérieur ou égal à B, seule la première peut être positive. Sinon, seule la seconde le peut. La somme donne toujours la distance.

### Pour aller plus loin

Après une pause, reconstruisez le calcul avec deux températures dont l’une est négative. Vérifiez la propriété sur des cas absents de l’exercice.

[Karpicke et Roediger · Apprendre en retrouvant une réponse](https://pubmed.ncbi.nlm.nih.gov/18276894/)

### Prédire le résultat avant d’exécuter

Un programme compare deux règles sur dix incidents. La règle A en détecte huit et produit huit fausses alertes. B en détecte six et produit deux fausses alertes. Quelle règle choisissez-vous si une omission coûte deux fois plus qu’une fausse alerte ? Puis cinq fois plus ?

### Écrire une prédiction réfutable

Notez votre choix et les deux totaux pour chacun des coûts. Une erreur de sens est fréquente : le nombre de détections indique ce qui a été trouvé. Les pénalités portent sur les incidents restés invisibles.

Donnez-vous un point si les deux classements sont corrects avant exécution. Accordez le second point si vous trouvez algébriquement le coût pour lequel les deux règles sont à égalité. Gardez vos réponses initiales.

### À résoudre sans aide

Quel changement du coût d’omission suffit à inverser la préférence ?

A · coût 2 = 12 · B · coût 2 = 10 · A · coût 5 = 18 · B · coût 5 = 22

Corrigé. A manque deux incidents et B en manque quatre. Pour un coût c, les bilans valent 8 + 2c et 2 + 4c. À c = 2, B gagne 10 contre 12. À c = 5, A gagne 18 contre 22. L’égalité a lieu à c = 3.

### Pour aller plus loin

Inventez une troisième règle, puis écrivez à quelle condition elle pourrait battre les deux premières. Un classement dépend du service à rendre.

[Karpicke et Roediger · Apprendre en retrouvant une réponse](https://pubmed.ncbi.nlm.nih.gov/18276894/)

### Repérer une erreur dans un calcul convaincant

Un assistant écrit : « Deux sites ont des taux d’échec de 1 % et 9 %. Le réseau est donc à 5 %. » Le premier site a traité 900 demandes, le second 100. Avant de corriger la phrase, précisez quelle question le chiffre de 5 % pourrait résoudre.

### Changer de point de vue

Imaginez deux tirages. Dans le premier, vous choisissez l’un des sites à pile ou face, puis une demande dans ce site. Dans le second, vous tirez uniformément une demande parmi les mille. Dessinez ou décrivez les deux arbres de probabilités.

Un point revient à la reconstitution exacte des effectifs. Un autre revient à la formulation de deux questions distinctes qui donnent les deux moyennes. Comparez au problème des sites fédérés de la page 108.

### À résoudre sans aide

Quel risque d’échec rencontre une demande prise au hasard dans le journal complet ?

Site A = 1 · Site B = 9 · Par site = 5 · Par demande = 1,8

Corrigé. On compte 900 × 0,01 = 9 échecs au premier site et 100 × 0,09 = 9 au second. Le risque empirique vaut 18 / 1 000 = 1,8 %. La moyenne de 5 % répond au premier tirage, où les sites reçoivent le même poids.

### Pour aller plus loin

Échangez les deux effectifs sans toucher aux taux. La moyenne par site reste à 5 %. Calculez la nouvelle moyenne par demande et expliquez son déplacement.

[J. A. Bowen et C. E. Watson · Teaching with AI, 2e édition](https://www.press.jhu.edu/books/title/54122/teaching-ai)

### Transférer le raisonnement à un autre métier

Une équipe de maintenance utilise une IA pour repérer les équipements en panne. Sur 1 000 équipements, dix sont défectueux. Le système en repère neuf et signale aussi 81 équipements sains. Le responsable évoque « 90 % de fiabilité ». Comment le conseiller ?

### Construire le tableau avant de nommer la mesure

Écrivez d’abord le nombre de défectueux signalés, de défectueux oubliés, d’équipements sains signalés et d’équipements sains laissés tranquilles. Pour chaque pourcentage, dites quel ensemble figure au dénominateur.

Accordez un point si vous retrouvez les quatre effectifs et un second si vous expliquez les conséquences pour une équipe capable de traiter seulement vingt dossiers par jour.

### À résoudre sans aide

Sur cent équipements signalés, combien de pannes attendrait-on si les mêmes proportions se maintenaient ?

Rappel = 90 · Précision = 10 · Exactitude = 91,8

Corrigé. On a 9 détections, 1 omission, 81 fausses alertes et 909 rejets corrects. Le rappel vaut 9 / 10 = 90 %, la précision 9 / 90 = 10 % et l’exactitude 918 / 1 000 = 91,8 %. Sur cent signalements comparables, on attend dix pannes.

### Pour aller plus loin

Traiter les 90 dossiers exige au moins cinq jours à capacité constante sans nouvelles arrivées. Pour prioriser les vingt premiers, il faudrait évaluer le classement. Les quatre effectifs seuls ne le permettent pas.

[F. Boyer · Les outils pour enseigner avec l’IA](https://www.editions-ellipses.fr/fr/accueil/17301-les-outils-pour-enseigner-avec-l-ia-guide-pratique-9782340118669.html)

### Défendre une décision sous contrainte

Vous devez choisir un service de prévision. Il faut au moins 95 réponses exactes et ponctuelles sur 100 et au plus 4 wattheures pour ce lot. Le service A obtient 97 succès pour 6 Wh, B en obtient 95 pour 4 Wh et C en obtient 92 pour 2 Wh.

### Préparer une défense en trois phrases

Formulez votre choix, la raison d’écarter chaque alternative et la limite de votre conclusion. Le jury vous demandera ensuite de refaire le choix avec un budget de 3 Wh. Notez votre réponse avant de consulter le corrigé.

Un point récompense le respect simultané des deux contraintes. Le second récompense une explication de ce que le lot permet réellement d’affirmer sur le service futur. Relisez au besoin les pages 114 et 115.

### À résoudre sans aide

Faut-il annoncer un vainqueur lorsque le budget descend à 3 Wh ?

Succès A = 97 · Succès B = 95 · Succès C = 92

Corrigé. À 4 Wh, seul B satisfait les deux limites. A dépasse le budget et C manque trois succès. À 3 Wh, aucun ne convient. Choisir C sans signaler la baisse de qualité reviendrait à modifier le contrat pendant la comparaison.

### Pour aller plus loin

Le résultat de B atteint exactement les deux seuils sur ce lot. Répétez les mesures sur des périodes à forte et faible charge avant de promettre ce niveau de service à de nouveaux utilisateurs.

[J. A. Bowen et C. E. Watson · Teaching with AI, 2e édition](https://www.press.jhu.edu/books/title/54122/teaching-ai)

### Démontrer sa compréhension sur un cas inédit

Rassemblez les cinq réponses que vous avez rédigées avant correction. Chaque tâche vaut deux points. Inscrivez vos notes dans le dernier notebook. Le profil fictif ci-dessous illustre la lecture du bilan. Il ne vous attribue aucun résultat.

Construire = 2 · Prédire = 1 · Critiquer = 0 · Transférer = 2 · Décider = 1

### Lire les preuves derrière la note

Le profil (2, 1, 0, 2, 1) totalise six points sur dix. Il montre une construction et un transfert réussis, mais aucune justification satisfaisante du choix du dénominateur. Un autre profil de six points pourrait avoir des besoins tout différents.

Pour chaque point perdu, retrouvez l’étape exacte qui manque. Écrivez un contre-exemple et préparez une seconde tentative avec d’autres nombres. Conservez les deux raisonnements séparément pour voir ce qui a changé.

### À résoudre sans aide

Deux sites affichent 2 % et 8 % de pertes. Leurs volumes sont de 200 et 800 demandes. Donnez les deux moyennes et expliquez leur différence sans relire la page 147.

Corrigé. La moyenne par site vaut 5 %. La moyenne par demande vaut (4 + 64) / 1 000 = 6,8 %. Le site qui perd le plus traite aussi quatre fois plus de demandes. Sa contribution domine le second calcul.

### Pour aller plus loin

Reprenez ce travail à distance du premier essai, sans aide, puis défendez votre solution oralement. Une note autoattribuée oriente les révisions. Elle ne certifie pas une maîtrise pratique.

[Karpicke et Roediger · Apprendre en retrouvant une réponse](https://pubmed.ncbi.nlm.nih.gov/18276894/)
