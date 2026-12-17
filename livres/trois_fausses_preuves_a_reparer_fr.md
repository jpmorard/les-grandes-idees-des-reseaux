# Trois preuves à passer au crible

Une démonstration peut contenir des égalités exactes et aboutir à une conclusion fausse. À deux, lisez chaque argument à voix haute. Le premier lecteur défend le raisonnement. Le second désigne la première étape injustifiée, propose un contre-exemple et répare la conclusion. Inversez les rôles.

## 1   La courbe est déterminée

« Nous avons mesuré trois couples. Les points sont alignés. Par deux points d’abscisses distinctes passe une seule droite. Toute règle qui reproduit ces trois mesures donnera donc 3 pour la prochaine abscisse, qui vaut 3. »

![Les observations sont (0,0), (1,1) et (2,2). À droite, deux courbes passent par ces mêmes points et se séparent ensuite.](trois_points_et_deux_regles_compatibles_fr.svg)

Cherchez un produit de trois facteurs qui s’annule aux trois abscisses observées. Ajoutez-le à la première règle. Les deux règles restent-elles d’accord en 3 ?

## 2   Le minimum est prouvé

« La fonction est dérivable sur toute la droite. En un minimum, sa pente est nulle. Nous avons trouvé un point où sa pente est nulle. Le minimum est donc atteint. »

Dessinez une courbe qui monte puis redescend. Écrivez son équation. Quelle propriété de la fonction permettrait de conclure à partir de la seule pente ?

## 3   Deux tests valent mieux qu’un

« Chacun de nos deux contrôles laisse passer une erreur sur dix parmi les réponses fausses. La probabilité qu’une réponse fausse passe les deux contrôles est donc un centième. »

Imaginez que les contrôles exécutent exactement le même programme sur la même entrée. Que devient le raisonnement ?

> Donnez pour chaque cas une conclusion exacte en modifiant le moins de mots possible. Votre partenaire peut-il encore la réfuter ?

# Réparer l’étape qui ne suit pas

## 1   La famille de règles a changé

La droite est bien unique. L’argument passe ensuite de la seule famille des droites à toutes les règles possibles. Considérons deux fonctions.

$$f(x)=x\qquad g(x)=x+x(x-1)(x-2)$$

Pour x égal à 0, 1 ou 2, l’un des trois facteurs est nul et les deux réponses sont identiques. Pour x égal à 3, la première donne 3 et la seconde donne 9. On peut conclure que toute fonction affine compatible donne 3. La restriction aux fonctions affines exprime ici un biais inductif.

## 2   L’implication a changé de sens

Au minimum intérieur d’une fonction dérivable, la dérivée s’annule. La réciproque est fausse. Pour f donnée par l’opposé du carré, la dérivée vaut zéro en 0. Pourtant, en 1, la valeur est déjà plus petite.

$$f(x)=-x^2\qquad f'(0)=0\qquad f(1)=-1<0=f(0)$$

Si la fonction est convexe et dérivable sur la droite, elle reste au-dessus de chacune de ses tangentes. Une tangente horizontale fournit alors une borne inférieure atteinte au point de contact. C’est bien un minimum, éventuellement partagé par plusieurs points.

## 3   Une condition manque au produit

Raisonnons uniquement sur les réponses fausses. A et B désignent le passage du premier et du second contrôle. Le second taux doit être calculé parmi les réponses que le premier a laissées passer.

$$P(A\cap B)=P(A)P(B\mid A)$$

Avec deux copies du même contrôle déterministe, B est certain quand A se produit. Le taux commun reste 10 %. Si les deux événements sont indépendants sur les réponses fausses, le second facteur vaut 0,1 et le taux commun vaut 1 %.

> À chaque « donc », nommez ce qui autorise le passage. Ici, il fallait préciser une famille, justifier une réciproque et contrôler une indépendance.
