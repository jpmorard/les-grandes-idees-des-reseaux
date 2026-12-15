# Couverture et erreur d’une prévision

On veut prédire la distance à une date future. Dans cet exemple fictif, la distance réelle est connue après coup pour 100 cibles. La méthode de référence conserve la dernière distance reçue. La méthode testée extrapole à partir de deux mesures.

## Déterminer les cas comparables

À l’instant de la décision, seules les mesures déjà reçues et assez récentes peuvent servir. Sur 100 cibles, la référence est disponible pour toutes, mais l’extrapolation dispose de deux mesures utilisables pour seulement 20. Sa couverture vaut 20 / 100 = 20 %.

## Mesurer l’erreur sur les mêmes cibles

Pour chaque cible, on calcule l’écart absolu entre la distance prévue et la distance réelle. Voici les erreurs pour les 20 cibles où les deux méthodes donnent une prévision.

| Nombre de cibles | Erreur de la référence | Erreur de l’extrapolation |
|---|---:|---:|
| 12 | 10 m | 6 m |
| 8 | 20 m | 18 m |
| Médiane sur les 20 | 10 m | 6 m |

L’extrapolation réduit ici l’erreur médiane sur les 20 cas comparables. Sur les 80 autres, le routeur peut garder la dernière distance. Si on évalue la politique entière, on inclut alors ces décisions de repli dans le bilan. Publiez le taux de couverture avec l’erreur, l’horizon et les règles de fraîcheur.

[Revenir à « Comparaisons appariées » dans Réseaux, p. 359](https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/Reseaux_Concevoir_experimenter_et_verifier_fr.pdf#page=360)
