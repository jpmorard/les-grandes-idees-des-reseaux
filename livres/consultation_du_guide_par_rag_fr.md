# Interroger le livre, puis vérifier la réponse

« Pourquoi les carrés des résidus donnent-ils la meilleure droite ? » Un lecteur peut chercher la règle de calcul ou demander ce qui la justifie. Pour répondre, il faut retrouver les hypothèses, puis le raisonnement.

![La question conduit à une recherche de passages. Un générateur propose une réponse que le lecteur confronte aux pages citées.](consultation_question_sources_reponse_fr.svg)

## Deux opérations et un contrôle

La génération augmentée par la recherche documentaire, ou RAG pour Retrieval-Augmented Generation, associe une recherche de passages à un modèle qui produit du texte en s’appuyant sur eux. Lewis et ses coauteurs étudient cette association dans l’article signalé page 227.

Découpons le livre en passages assez longs pour conserver une hypothèse avec sa conclusion. Chaque fiche garde son texte, la page, l’édition et des mots décrivant le calcul. Un index permet de retrouver des fiches à partir de la question.

## Une expérience locale

Le notebook utilise quatre extraits du guide. Il classe les fiches et compose une réponse par assemblage de citations. On peut lui fournir une fonction de génération pour essayer une reformulation. La version autonome fonctionne sans modèle de langue ni envoi de données.

> Une référence exacte suffit-elle à justifier une réponse ?

**Corrigé.** La page 173 calcule un score à partir de résidus. Elle ne démontre pas pourquoi la loi normale conduit aux carrés. Il faut ouvrir la page 192 pour examiner cet argument.

# Quels passages remonter en premier ?

Réduisons la question à deux mots, « résidus » et « carrés ». Dans notre petit index, une coordonnée par mot vaut 1 si le mot est présent et 0 sinon. La requête et chaque fiche deviennent ainsi des vecteurs. Le cosinus compare leurs directions.

$$s(q,d)=\frac{q^\top d}{\|q\|\,\|d\|}=\frac{\mathrm{nombre\ de\ mots\ communs}}{\sqrt{|q|\,|d|}}$$

Dans la dernière écriture, les barres comptent les mots distincts. Le score est défini pour deux vecteurs non nuls. Si la question ne contient aucun terme reconnu, on demande une précision.

## Refaire le classement à la main

La page 192 porte les mots « résidus, carrés, densité ». La page 194 porte « résidus, carrés, projection ». La page 173 porte « résidus, score ». La page 193 porte « alerte, probabilité ». Ces mots ont été choisis à la main pour l’expérience.

> Calculez les quatre scores. Combien de pages faut-il garder pour trouver les deux justifications ?

**Corrigé.** Les pages 192 et 194 donnent chacune 2 divisé par la racine de 6, environ 0,816. La page 173 donne 1/2. La page 193 donne zéro. Pour départager les ex aequo, prenons la première page dans l’ordre du livre. Garder une seule page ferait perdre la preuve géométrique.

## Que change une représentation apprise ?

Un modèle peut apprendre à rapprocher « erreur au carré » et « perte quadratique » même sans mot commun. Le score devient alors tributaire des exemples d’apprentissage. Dans les deux cas, c’est un critère de tri. La valeur 0,816 ne représente pas une probabilité que la réponse soit vraie.

# De deux passages à une réponse justifiée

Reprenons les deux premières fiches. Pour chaque affirmation, retrouvons exactement ce que la page permet d’écrire. Les guillemets ci-dessous signalent les mots du guide.

## La justification statistique, page 192

« L’indépendance conditionnelle donne un produit des n densités. » Il faut aussi lire la première phrase d’hypothèses. Sous des erreurs normales indépendantes et centrées, de même écart-type connu, le logarithme négatif de la vraisemblance vaut une constante plus un multiple positif de la somme des carrés. Les deux critères choisissent la même droite.

## La justification géométrique, page 194

« Le résidu est ainsi perpendiculaire au plan entier. » Dans cet exemple, déplacer les prévisions dans le plan ajoute le carré de la longueur du déplacement à l’erreur totale. La règle des moindres carrés prend alors le sens d’une projection.

## Éprouver une phrase proposée par le modèle

« La droite est donc unique et restera la meilleure en heure de pointe. » À quel endroit précis la réponse dépasse-t-elle ses sources ?

**Corrigé.** La page 194 établit l’unicité pour ces charges distinctes. Si toutes les charges sont identiques, plusieurs couples de coefficients conviennent. Aucune des deux pages ne teste les heures de pointe. La page 173 montre justement qu’une droite parfaite sur une période peut donner un mauvais résultat sur une autre.

> Réponse courte possible. Le modèle d’erreur explique le choix des carrés, page 192. La projection donne la droite qui les minimise, page 194. Pour conclure sur la pointe, il manque un contrôle représentatif de cette période.

# Quand le livre ne permet pas de répondre

« Quelle sera la latence demain à midi dans mon réseau ? » Même si le moteur retrouve des exemples de délais, les quatre fiches ne contiennent ni mesure de ce réseau ni prévision validée pour demain. Une réponse utile précise ce qui manque et invite à fournir des mesures datées.

## Évaluer la recherche séparément

Revenons à la première question. Avant de lancer la recherche, un lecteur a retenu deux pages pertinentes, 192 et 194. La précision est la part de passages utiles parmi ceux qu’on propose. Le rappel est la part des passages utiles qu’on a retrouvés.

Si A désigne les pages attendues et B les pages proposées, les deux fractions, dans cet ordre, s’écrivent pour des ensembles non vides

$$P=\frac{|A\cap B|}{|B|},\qquad R=\frac{|A\cap B|}{|A|}.$$

> Que donnent ces deux fractions si l’on propose une page, deux pages, puis trois pages du classement ?

**Corrigé.** Avec une page, la précision vaut 1 et le rappel 1/2. Avec deux, tous deux valent 1. Avec trois, la précision tombe à 2/3 et le rappel reste à 1. Ce bilan vaut pour cette question et cette sélection de référence.

## Évaluer la réponse

Pour chaque phrase, notez la page, le passage et l’hypothèse qui la soutiennent. Signalez une contradiction ou une absence de preuve. Vérifiez à part les nombres. Une page citée peut exister et soutenir une autre affirmation.

Refaites l’essai sur des questions inédites, avec des synonymes et des cas sans réponse. Comptez à part les refus justifiés, les refus inutiles et les réponses inventées. Conservez l’édition du livre, les passages transmis, la question et la réponse pour pouvoir refaire le contrôle.
