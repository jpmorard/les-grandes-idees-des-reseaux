# Répondre ou demander une vérification ?

L’assistant de la page 218 consulte le guide. Avant d’envoyer sa réponse, il peut demander à une personne de la vérifier. Comment réserver cette aide aux cas où elle évite le plus d’erreurs ?

## 1   Une décision par question

Une réponse juste coûte zéro point. Une réponse fausse coûte cinq points. Une vérification coûte un point et corrige toute erreur dans ce premier modèle. L’assistant estime la probabilité p que sa réponse soit juste. Pour le calcul, supposons cette probabilité fiable dans chaque groupe.

![Vingt questions se répartissent en trois groupes. Dix ont une probabilité de réussite de 0,9, cinq de 0,8 et cinq de 0,4.](abstention_repondre_ou_faire_verifier_fr.svg)

Si p vaut 0,9, quel est le coût moyen d’une réponse immédiate ? Comparez-le au coût de la vérification. Recommencez pour 0,8 et 0,4. À partir de quelle valeur de p peut-on répondre sans augmenter le coût moyen ?

## 2   Comparez les services rendus

Sur ces vingt questions, comparez quatre politiques. Répondez à tout. Faites tout vérifier. Répondez seulement au groupe A. Enfin, répondez aux groupes A et B. Pour chacune, donnez le coût total attendu et la part de réponses immédiates, appelée couverture.

Calculez aussi la proportion attendue d’erreurs parmi les réponses immédiates quand il y en a. Deux politiques de même coût peuvent-elles offrir une couverture différente ?

## 3   Éprouvez la règle

La personne peut vérifier cinq réponses au maximum. Lesquelles lui confier ? Et si elle n’élimine pas toutes les erreurs ? Supposez qu’après vérification, le risque résiduel d’erreur soit de 10 % dans chaque groupe.

> Dans une application réelle, comment contrôleriez-vous la fiabilité des trois probabilités annoncées ?

# Donner un prix à l’abstention

## Une comparaison locale

Une réponse immédiate est fausse avec probabilité 1 - p. Son coût moyen vaut cinq fois cette probabilité. La vérification parfaite coûte un point. Comparons les deux décisions.

$$5(1-p)\leq 1\quad\Longleftrightarrow\quad p\geq 0{,}8$$

Le coût moyen d’une réponse vaut 0,5 dans A, 1 dans B et 3 dans C. Dans B, les deux choix sont à égalité. La vérification fait économiser deux points par question de C.

## Le coût et la couverture

Tout envoyer sans vérification donne une couverture de 100 %. On attend une erreur dans A, une dans B et trois dans C. Le coût total moyen vaut 25 points et le taux moyen d’erreur 25 %.

Tout vérifier coûte 20 points. La couverture est nulle. Le taux d’erreur parmi les réponses immédiates est indéfini car il n’y en a aucune.

Répondre à A seul coûte en moyenne 5 points d’erreurs et 10 de vérification. La couverture vaut 50 %. On attend une erreur parmi dix réponses immédiates, soit 10 %.

Répondre à A et B coûte en moyenne 10 points d’erreurs et 5 de vérification. La couverture atteint 75 %. On attend deux erreurs parmi quinze réponses immédiates, soit environ 13,33 %.

## Une contrainte change la décision

Avec cinq vérifications, on les réserve à C. Si la vérification laisse un risque de 10 %, son coût moyen passe à 1 + 5 fois 0,1, soit 1,5. Le seuil de réponse descend à 0,7. Le choix reste ici le même et le coût total moyen passe à 17,5 points.

Dans un vrai système, comparez les scores aux fréquences observées sur un lot indépendant, y compris pour celles que vous avez fait vérifier. Mesurez aussi le temps d’attente et les erreurs après relecture.

> Indiquez ensemble la couverture, les erreurs parmi les réponses envoyées et le coût de la vérification.
