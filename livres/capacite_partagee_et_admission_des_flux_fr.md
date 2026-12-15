# Capacité partagée et admission des flux

Deux chemins distincts convergent sur un lien commun. Dans cet exemple fictif, ce lien peut transporter 10 Mbit/s de données utiles et 7 Mbit/s sont déjà affectés. Il reste 3 Mbit/s pour les deux chemins réunis.

| Demande | Débit demandé au total | Marge sur le lien |
|---|---:|---:|
| Avant admission | 0 Mbit/s | 3 Mbit/s |
| Après admission du flux A | 2 Mbit/s | 1 Mbit/s |
| Flux B en plus du flux A | 4 Mbit/s au total | Déficit de 1 Mbit/s |

## Vérifier l’ensemble des réservations

Les flux A et B demandent chacun 2 Mbit/s. Chacun pourrait passer seul. Ensemble, ils demandent 4 Mbit/s sur le même lien, qui n’en offre que 3. Si la politique admet A en premier, il reste 1 Mbit/s. Pour B, il faut un autre chemin, une demande réduite ou un report.

Avant d’activer un chemin, vérifiez tous les liens traversés et les autres ressources communes, comme le temps d’antenne d’un même canal. Une même capacité disponible se compte une seule fois. Travaillez dans le même sens, à la même couche et sur le même intervalle de mesure.

Le débit annoncé par le modem est une observation. Le routeur vérifie sa fraîcheur et tient compte des ressources déjà affectées avant d’admettre un flux.

[Revenir à « Flots et capacités » dans Réseaux, p. 99](https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/Reseaux_Concevoir_experimenter_et_verifier_fr.pdf#page=100)

[Revenir à « DLEP » dans Réseaux, p. 170](https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/Reseaux_Concevoir_experimenter_et_verifier_fr.pdf#page=171)
