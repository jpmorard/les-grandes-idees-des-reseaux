# Du Doppler à la décision de routage

Un mobile s’éloigne d’un relais. Le routeur veut savoir si le lien risque de se dégrader avant que le chemin de secours puisse être activé. Les valeurs de cette fiche sont fictives.

## 1. Estimer la vitesse de séparation

À 0,0 s, la distance mesurée vaut 80 m. À 1,0 s, elle vaut 90 m. En une seconde, la distance augmente de 10 m. La vitesse de séparation estimée par les positions vaut donc +10 m/s.

Sur le trajet direct, le modem mesure un décalage de −120 Hz sur la porteuse de 3 GHz, après correction du décalage des oscillateurs. En prenant c ≈ 300 000 000 m/s, la vitesse le long du lien vaut −c × Δf / f = +12 m/s. Le signe positif indique que la distance augmente. Pour un déplacement perpendiculaire au lien, le décalage est nul à cet instant.

## 2. Combiner les deux estimations

Supposons deux estimations de la même vitesse, sans biais et avec des erreurs indépendantes. Leurs écarts-types valent 4 m/s pour les positions et 2 m/s pour le Doppler. Les poids sont proportionnels à l’inverse des variances. Les poids 1/16 et 1/4 deviennent 1/5 et 4/5 une fois normalisés.

La vitesse combinée vaut (1/5 × 10) + (4/5 × 12) = 11,6 m/s. Un Doppler déduit de ces mêmes positions réutilise leur information. Dans ce cas, l’hypothèse d’indépendance doit être revue.

## 3. Prévoir à l’heure de l’activation

Le routeur décide à 1,2 s. Les deux mesures de distance lui sont parvenues et la plus ancienne a 1,2 s, sous la limite d’âge fixée à 1,5 s. Il peut activer le secours à 1,7 s. On suppose la vitesse constante sur ce court intervalle. Depuis la dernière mesure à 1,0 s, il s’écoule 0,7 s jusqu’à l’activation. La distance prévue vaut 90 + 11,6 × 0,7 ≈ 98,1 m.

## 4. Préparer le secours

Avec un seuil d’alerte fixé à 95 m dans cet exemple, le routeur prépare le secours. À l’activation, il vérifie que le chemin est joignable et que sa capacité disponible suffit. Si les mesures ont dépassé leur limite d’âge à la décision, il applique les coûts de référence aux liens encore valides. Une obstruction peut couper le lien même si la distance évolue peu.

[Revenir à « Mobilité, Doppler et temps de cohérence » dans Réseaux, p. 283](https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/Reseaux_Concevoir_experimenter_et_verifier_fr.pdf#page=284)

Pour approfondir la géométrie des distances : [Le chemin le plus court n'est pas toujours une ligne droite](geodesique_et_routage_fr.md).
