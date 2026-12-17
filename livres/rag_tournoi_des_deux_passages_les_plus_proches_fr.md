# Quels passages garder sans tout trier ?

Pour répondre à une question, un système de génération augmentée par recherche documentaire (RAG) doit retenir deux passages parmi huit. Les distances à la question sont déjà calculées. Elles sont toutes différentes. La plus petite désigne le passage le plus proche.

## 1   Organisez un tournoi

À chaque duel, comparez deux distances et gardez la plus petite. Recopiez le tableau et inscrivez la lettre du gagnant à chaque étape. Notez aussi les adversaires que chaque gagnant a battus directement.

![Les distances des passages A à H sont 0,34, 0,11, 0,65, 0,17, 0,28, 0,56, 0,41 et 0,23. Comparez A et B, C et D, E et F, G et H, puis les gagnants voisins.](rag_tournoi_huit_passages_par_distance_fr.svg)

> Qui est le deuxième passage le plus proche ? Est-ce forcément celui qui perd la finale ? Cherchez le contre-exemple dans votre tableau.

## 2   Réutilisez les comparaisons

Le vainqueur a disputé trois duels. Expliquez pourquoi le deuxième figure parmi ses trois adversaires directs. Combien de comparaisons faut-il encore pour le trouver ? Comparez avec deux recherches successives du minimum, en retirant le premier gagnant avant la seconde.

## 3   Généralisez le raisonnement

Supposez que le nombre de passages soit une puissance de deux, au moins égale à deux. Combien de perdants y a-t-il en tout ? Combien de tours joue le vainqueur ? Déduisez-en le coût de la sélection des deux premiers.

## 4   Revenez au livre

Page 216, les deux premiers passages obtiennent le même score de similarité. Comment adapter le tournoi sans perdre l’un des deux ? Que faudrait-il encore vérifier avant de citer le texte retenu ?

Adapté de CentraleSupélec, informatique, filière MPI, 2024, questions 13 et 14. Le sujet porte sur le jeu de go. Nous transposons la sélection des voisins à la recherche de passages.

# Le deuxième a perdu contre le premier

## Une finale trompeuse

Les premiers duels donnent B, D, E et H. Au tour suivant, B bat D et H bat E. La finale oppose donc B à H. B gagne avec une distance de 0,11. Pourtant, D était plus proche que H. Sa distance était de 0,17 contre 0,23 pour H.

Seuls A, D et H ont perdu directement contre B. Comparons A et D, puis le gagnant D à H. Le résultat est B puis D. On a effectué quatre comparaisons, puis deux, puis une pour la finale et deux pour départager les adversaires de B.

$$4+2+1+2=9\qquad\mathrm{contre}\qquad 7+6=13$$

Le second calcul correspond à deux recherches successives du minimum sans réutiliser les duels. Chaque recherche élimine un candidat par comparaison.

## Pourquoi la liste des adversaires suffit-elle ?

Le deuxième a forcément perdu un duel. Son adversaire avait une distance plus petite. Or un seul passage est plus proche que lui. Il a donc rencontré le premier, éventuellement dès le premier tour.

On peut aller plus loin. Imaginons une méthode qui ne consulte les distances que par comparaisons. Si elle ne comparait jamais les deux plus petites, on pourrait échanger leurs valeurs. Toutes ses comparaisons garderaient le même résultat, mais le gagnant changerait. La méthode se tromperait dans l’un des deux cas.

## Du tournoi à la formule

Avec n passages, le premier tournoi élimine n - 1 candidats. Le nombre de candidats est divisé par deux à chaque tour. Le vainqueur joue donc k tours et garde en mémoire k adversaires. Trouver le meilleur de ces adversaires demande k - 1 comparaisons.

$$n=2^k\qquad (n-1)+(k-1)=n+\log_2 n-2$$

Pour 1 024 passages, dix adversaires restent à examiner. Il suffit de 1 023 + 9 = 1 032 comparaisons, contre 2 045 avec deux recherches successives.

## Deux passages proches peuvent-ils faire preuve ?

À la page 216, préférez le plus grand score de similarité. En cas d’égalité, préférez le plus petit numéro de page. Les pages 192 et 194 sont toutes deux retenues. L’une justifie le passage aux carrés, l’autre la projection.

> Le tournoi classe des distances déjà connues. Les neuf comparaisons excluent leur calcul. Vérifiez ensuite que chaque passage cité justifie bien l’affirmation.
