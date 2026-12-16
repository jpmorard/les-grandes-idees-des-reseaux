# Deux sondes, deux débits, une seule liaison

Pendant la même minute, deux sondes estiment le débit d’un même trafic. La première annonce 100 mégabits par seconde (Mbit/s), la seconde 110. Entre les deux, aucun paquet ne se perd ni ne s’ajoute et le volume en attente reste constant. Annonceriez-vous 105 Mbit/s ?

![Les deux sondes voient le même trafic. La dispersion de la seconde est deux fois plus grande.](fusion_sondes_en_serie_fr.svg)

## Ce que l’on sait avant de lire les sondes

Sur un banc d’essai, on a répété les mesures à débit fixé. Chaque sonde donne en moyenne la valeur vraie. On dit qu’elle est sans biais. Les écarts-types des erreurs valent 2 Mbit/s pour A et 4 Mbit/s pour B. Supposons ces précisions connues et les erreurs indépendantes.

> Un écart-type deux fois plus petit justifie-t-il un poids double ?

## Essayer la moyenne simple

Notons A et B les mesures aléatoires. Leurs variances sont les carrés des écarts-types. Pour la moyenne (A + B) / 2, par combien faut-il diviser la somme de ces variances ?

**Corrigé.** Les variances s’ajoutent ici par indépendance. Diviser la somme des mesures par 2 divise sa variance par 4. On obtient (4 + 16) / 4 = 5 en (Mbit/s)². La sonde A seule avait une variance de 4. Une moyenne peut donc dégrader la précision.

[Frédéric Meunier · Optimal linear estimator of origin-destination flows with redundant data, p. 1](https://fred-meunier.github.io/OD.pdf#page=1)

# D’où viennent les poids 80 % et 20 % ?

Donnons à A le poids w et à B le poids 1 - w. La somme des poids vaut un. Si chaque sonde indique en moyenne le débit vrai, la combinaison aussi. Il reste à rendre ses fluctuations aussi faibles que possible.

> D = w × A + (1 - w) × B

![La parabole de la variance passe par 5 à poids égaux et atteint son minimum de 3,2 pour w égal à 0,8.](fusion_variance_minimale_fr.svg)

## Prouver le minimum

Les erreurs sont indépendantes. La variance de D vaut donc V(w) = 4w² + 16(1 - w)². Développez les carrés et vérifiez l’égalité ci-dessous. Quelle valeur de w annule le carré ?

> V(w) = 20w² - 32w + 16 = 20(w - 0,8)² + 3,2

**Corrigé.** Un carré est positif ou nul. Le minimum 3,2 est atteint pour w = 0,8. Le débit estimé vaut 0,8 × 100 + 0,2 × 110 = 102 Mbit/s. Son écart-type vaut environ 1,79 Mbit/s.

## Une règle à réutiliser

Avec deux variances positives a et b, le poids de A vaut b / (a + b). On retrouve ce poids en divisant 1/a par la somme 1/a + 1/b. Les poids sont proportionnels aux inverses des variances. Ici A reçoit quatre fois le poids de B.

Inversez les poids. Quel débit et quelle variance obtenez-vous ? On trouve 108 Mbit/s et 10,4 (Mbit/s)². La valeur mesurée la plus élevée ne mérite pas, à elle seule, davantage de poids.

# Une sonde très stable peut se tromper

Un réglage a changé depuis l’étalonnage. B surestime désormais le débit de 6 Mbit/s en moyenne. Sa dispersion est inchangée et ses fluctuations restent indépendantes de celles de A. Faut-il conserver les poids précédents ?

![L’erreur quadratique moyenne de la fusion passe de 3,2 à 4,64 quand la seconde sonde est biaisée.](fusion_biais_et_precision_fr.svg)

## Séparer dispersion et décalage

Écrivez l’erreur comme la somme de son biais et d’une fluctuation de moyenne nulle. En élevant au carré puis en prenant la moyenne, le terme croisé disparaît. Il reste deux termes, dans la même unité.

> Erreur quadratique moyenne = variance + biais²

Quelle part du décalage traverse la fusion si B conserve un poids de 0,2 ? Comparez la nouvelle erreur à celle de A seule.

**Corrigé.** Le biais transmis vaut 0,2 × 6 = 1,2 Mbit/s. L’erreur quadratique moyenne atteint 3,2 + 1,2² = 4,64 en (Mbit/s)². A seule reste à 4. Si le décalage est connu et stable, on peut le soustraire à B avant la fusion.

## Et si l’on duplique la même mesure ?

Deux copies de A ont la même moyenne que A à chaque essai. Leur moyenne garde donc une variance de 4. La formule pour deux erreurs indépendantes aurait annoncé 2. Avant de fusionner des mesures, vérifiez si elles proviennent du même compteur.

# Quand le trafic se partage

Une liaison se divise en deux branches qui aboutissent à la même destination. La sonde A estime le débit entrant à 100 Mbit/s. En sortie, B indique 63 et C indique 45 Mbit/s. Sur le même intervalle, il n’y a ni perte, ni duplication, ni variation du volume en attente.

![A mesure le total, B et C mesurent deux parts complémentaires. Le débit total peut donc être estimé de deux façons.](fusion_branchement_et_laplacien_fr.svg)

## Quelles mesures peut-on comparer ?

Les trois erreurs sont indépendantes et sans biais. Leurs variances valent respectivement 4, 4 et 8 en (Mbit/s)². Pourquoi la moyenne des trois indications n’est-elle pas un estimateur du débit total sans biais ?

> Débit entrant = débit de la branche haute + débit de la branche basse

**Corrigé.** B et C mesurent des parts. Leur somme estime le total à 108 Mbit/s avec une variance de 4 + 8 = 12. On combine A et cette somme. Le poids de A vaut 12 / 16 = 0,75. On obtient 0,75 × 100 + 0,25 × 108 = 102 Mbit/s.

## Retrouver le laplacien de la page 101

Plaçons les valeurs 0 au départ, 1 à destination et w à la bifurcation. Le laplacien utilisé par Meunier pondère les liaisons par leurs variances.

> À la bifurcation, 4w + (4 + 8)(w - 1) = 0, ce qui donne w = 0,75.

La différence entre les valeurs aux deux bouts de chaque liaison donne son coefficient. Chaque chemin reçoit au total 0,75 + 0,25 = 1.

[Frédéric Meunier · Estimateur de variance minimale et laplacien pondéré, théorème 1, p. 4](https://fred-meunier.github.io/OD.pdf#page=4)
