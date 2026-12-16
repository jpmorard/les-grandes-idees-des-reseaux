# D’où vient l’erreur sur une nouvelle mesure ?

Fixons une charge. La vraie durée moyenne vaut 10 ms. Autour de cette valeur, la prochaine mesure fluctue de 2 ms dans un sens ou dans l’autre, à chances égales. Selon l’échantillon d’apprentissage, un modèle prévoit 10 ou 12 ms, à chances égales aussi.

![Les prévisions 10 et 12 ont pour moyenne 11. Les mesures 8 et 12 ont pour moyenne 10. Les deux centres sont séparés de 1 ms.](dispersion_et_erreur_en_test_fr.svg)

## Trois écarts à distinguer

Le biais est la différence entre la prévision moyenne et la vraie moyenne, ici 1 ms. La variance des prévisions vaut 1 ms². La variance du bruit de mesure vaut 4 ms². Supposons que la nouvelle mesure Y soit indépendante de la prévision F à cette charge.

$$F-Y=(F-\mathrm{E}F)+(\mathrm{E}F-\mathrm{E}Y)+(\mathrm{E}Y-Y)$$

Élevons au carré et prenons l’espérance. Les deux termes centrés sont de moyenne nulle. Leur produit aussi, par indépendance. Les trois termes croisés disparaissent.

$$\mathrm{E}[(F-Y)^2]=\mathrm{Var}(F)+(\mathrm{E}F-\mathrm{E}Y)^2+\mathrm{Var}(Y)$$

> Vérifiez le total en croisant chaque prévision avec chaque mesure.

**Corrigé.** Les quatre carrés valent 4, 4, 16 et 0. Leur moyenne vaut 6 ms², soit 1 + 1 + 4. Même prévoir toujours 10 laisserait 4 ms² d’erreur moyenne. Réutiliser la mesure pendant l’apprentissage invaliderait l’argument d’indépendance.

# Combien vaut une fréquence sur cent essais ?

Sur n essais indépendants ayant la même probabilité d’erreur p, notons U la fraction d’erreurs. On voudrait contrôler la probabilité que U s’écarte de p d’au moins une quantité a strictement positive.

## Commencer par une variable positive

Si une variable Z positive ou nulle dépasse ou atteint un seuil b positif, elle contribue au moins b à la moyenne sur cet événement. Ailleurs, sa contribution reste positive ou nulle. En prenant l’espérance, on obtient l’inégalité de Markov.

$$Z\geq b\,\mathbf{1}_{Z\geq b}\quad\Longrightarrow\quad P(Z\geq b)\leq \frac{\mathrm{E}[Z]}{b}$$

> Comment choisir Z pour traiter d’un seul coup les deux sens d’écart ?

Prenons le carré de U - p et le seuil a au carré. La moyenne de U vaut p. L’espérance du carré est donc sa variance. C’est l’inégalité de Bienaymé et Tchebychev appliquée à U.

$$P(|U-p|\geq a)\leq\frac{\mathrm{Var}(U)}{a^2}=\frac{p(1-p)}{na^2}\leq\frac{1}{4na^2}$$

Chaque indicateur a pour variance p(1 - p). Les variances s’ajoutent par indépendance et la division par n divise la variance par n². Enfin p(1 - p) vaut 1/4 moins le carré de p - 1/2.

## Lire la borne honnêtement

Avec cent essais et a égal à 0,10, quelle garantie obtient-on ? Et si les cent lignes sont cent copies d’un seul essai ?

**Corrigé.** La probabilité d’un écart d’au moins dix points de pourcentage est au plus 0,25. La borne peut être large. Cent copies gardent la variance d’un seul indicateur. Le facteur cent disparaît.

# Vingt modèles et aucune faute

Une équipe prépare vingt règles avant de consulter cent exemples de contrôle indépendants, de même loi que les futures observations. Les règles peuvent avoir été apprises sur un autre jeu indépendant. L’équipe teste tout et retient une règle sans faute. Quelle part du succès peut venir du choix entre vingt essais ?

## Commencer par une règle

Son risque réel est sa probabilité d’erreur sur une nouvelle observation. Si ce risque est au moins r, la probabilité de réussir les n contrôles est au plus (1 - r) puissance n. Il faut réussir chaque contrôle.

## Payer le prix de la recherche

L’événement redouté est qu’au moins une mauvaise règle passe tous les contrôles. La probabilité d’une réunion d’événements ne dépasse pas la somme de leurs probabilités. Notons B cet événement. Pour m règles, on obtient donc

$$P(B)\leq m(1-r)^n.$$

Les règles peuvent se tromper sur les mêmes cas. La somme reste une borne. En fixant le membre de droite à 0,05, on trouve le seuil suivant.

$$r=1-(0{,}05/m)^{1/n}$$

Pour cent contrôles, ce seuil vaut environ 2,95 % avec une règle et 5,82 % avec vingt. C’est une mesure simple de la complexité d’un ensemble fini. La garantie porte sur les tirages répétés du jeu de contrôle.

> Peut-on compter pour une règle un programme qui mémorise toutes les réponses du contrôle ?

**Corrigé.** Ce programme dépend du contrôle. Prenez des entrées continues sans répétition et des étiquettes à pile ou face. Il peut répondre parfaitement aux cent questions connues et rester à 50 % d’erreur sur les nouvelles. La liste devait être fixée avant de voir les réponses.

## Que peut-on apprendre de l’échantillon ?

Le biais inductif désigne les hypothèses et les préférences qui guident les prédictions sur des cas nouveaux. Dans le deuxième défi de la page 231, plusieurs règles réussissent sur tous les exemples fournis. Avec des observations contradictoires, on peut plutôt chercher à réduire l’erreur moyenne ou à estimer une probabilité.

Dans les deux cas, on juge la généralisation sur des observations indépendantes de l’apprentissage et du choix du modèle, représentatives de l’usage prévu.

# Une bonne décision peut être trop sûre

Un classifieur annonce la première classe sur quatre cas de validation. Il a raison trois fois. Pour chaque cas, les deux scores avant conversion en probabilités valent ln 9 et zéro. La première classe reçoit donc une probabilité de 9/10.

## Changer une température

Guo et ses coauteurs étudient une correction simple. On divise les scores par une même température T strictement positive avant le softmax. La probabilité de la première classe devient

$$p_T=\frac{\exp((\ln 9)/T)}{1+\exp((\ln 9)/T)}.$$

À T = 2, le numérateur vaut 3 et la probabilité vaut 3/4. L’ordre des scores reste identique. Le nombre de bonnes réponses aussi. La perte logarithmique, elle, tient compte de la confiance.

## Vérifier le réglage sans confondre les jeux

Sur ces quatre cas, la perte moyenne en nats et sa dérivée par rapport à la probabilité annoncée sont

$$L(p)=-\frac{3\ln p+\ln(1-p)}{4},\qquad L'(p)=\frac{4p-3}{4p(1-p)}.$$

La dérivée change de signe en 3/4. Le choix T = 2 minimise donc la perte sur ces cas. Elle passe d’environ 0,655 à 0,562 nat.

> Sur une nouvelle série indépendante de dix cas aux mêmes scores, neuf décisions sont justes. Quel réglage obtient la plus faible perte ?

**Corrigé.** En remplaçant trois quarts par neuf dixièmes dans le calcul, le minimum revient à T = 1. Une amélioration sur la validation peut disparaître en test. On apprend les poids sur l’entraînement, on choisit T sur la validation et on évalue le choix figé sur le test. Réutiliser le test pour ajuster T exigerait un nouveau contrôle.
