# Le chemin le plus court n'est pas toujours une ligne droite

Complément à *Réseaux — Concevoir, expérimenter et vérifier*, section mobilité et routage (p. 283). Voir aussi [Du Doppler à la décision de routage](doppler_prevision_et_decision_de_routage_fr.md).

![Deux chemins sur une sphère](geodesique_et_parallele_fr.svg)

**Question.** Deux villes fictives à 45° N sont séparées de 120° de longitude. Pourquoi le chemin le plus court remonte-t-il vers le nord ?

Sur une sphère de rayon R, les méridiens convergent et le parallèle de latitude φ a pour circonférence 2πR cos φ. À 60°, un degré de longitude coûte moitié moins qu'à l'équateur. Mais remonter vers le pôle coûte aussi de la distance.

La métrique sphérique est
$$ds^2=R^2(d\varphi^2+\cos^2\varphi\,d\lambda^2).$$
Les angles sont en radians. La géodésique minimise la longueur intégrée entre les deux points. Sur la sphère, le plus court arc de grand cercle a pour longueur
$$d_g=R\arccos(\sin^2\varphi+\cos^2\varphi\cos\Delta\lambda).$$
Le trajet suivant le parallèle a pour longueur
$$d_p=R\cos\varphi\,|\Delta\lambda|.$$

Avec R = 6 371 km, on obtient 8398 km contre 9435 km, soit une économie de 11.0 %. Le sommet de l'arc atteint environ 63,4° N. La figure est une projection azimutale équidistante centrée sur le pôle, qui conserve les distances radiales, pas toutes les distances. Sur Mercator, le parallèle est horizontal et la géodésique est courbe. Une Terre ellipsoïdale requiert un autre calcul.

## Du globe au réseau
La métrique générale s'écrit $ds^2=\sum_{ij}g_{ij}(x)dx^idx^j$. Dans un graphe, on minimise plutôt la somme des coûts des arêtes admissibles. Distance, latence, capacité et disponibilité ne sont pas interchangeables. Une liaison radio directe suit une corde dans l'espace, non un arc de surface ; la visibilité et le bilan de liaison doivent être vérifiés. La géodésique terrestre ne garantit donc pas un chemin réseau réalisable.

[TP Python](tp_geodesique_et_parallele_fr.ipynb).
