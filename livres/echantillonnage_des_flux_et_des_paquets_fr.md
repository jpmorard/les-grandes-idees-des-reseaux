# Un éléphant parmi cent flux

Un flux regroupe ici les paquets d’une même communication pendant une minute. Dans une trace fictive, 99 flux courts, les « souris », envoient un paquet chacun. Un flux long, l’« éléphant », en envoie 901. Fermez les yeux et tirez au hasard. Quelle chance avez-vous de tomber sur l’éléphant ?

![Une case sur cent représente le gros flux. Ses 901 paquets occupent presque toute la seconde barre.](flux_deux_populations_fr.svg)

## Deux façons de tirer au sort

Écrivez chaque identifiant de flux sur un billet. Recommencez en écrivant cette fois un billet par paquet, avec l’identifiant du flux auquel il appartient. Dans chaque urne, tous les billets ont la même chance de sortir.

> Quelle est la proportion de billets de l’éléphant dans chaque urne ?

**Corrigé.** La première contient 100 billets, dont un pour l’éléphant. La seconde en contient 99 + 901 = 1 000, dont 901 pour l’éléphant. On obtient 1 % des flux et 90,1 % des paquets. Les deux réponses sont exactes.

## De quelle population parle-t-on ?

Pour dimensionner une table avec une entrée par flux, comptez les identifiants. Pour estimer le travail d’un équipement qui traite chaque paquet à coût constant, comptez les paquets. Pour connaître le débit en octets par seconde, il manque la taille des paquets.

[Chabchoub, Fricker, Meunier et Tibi · Analysis of an algorithm catching elephants on the Internet, p. 1](https://fred-meunier.github.io/AdaptativeBloom.pdf#page=1)

# Une sonde réglée à 1 %

La sonde conserve chaque paquet avec une probabilité p de 1 %, indépendamment des autres. Elle inscrit un flux dans son journal dès qu’elle en voit un paquet. Une souris a donc une chance sur cent d’y figurer. Et l’éléphant ?

![La probabilité de voir un flux croît avec le nombre de paquets, de 1 % à près de 100 %.](flux_chance_de_detection_fr.svg)

## Passer par l’événement contraire

Pour manquer un flux de n paquets, il faut les manquer tous. Chaque échec a une probabilité 1 - p. L’indépendance permet de multiplier ces n probabilités. Le complément donne la chance de voir le flux au moins une fois.

> P(flux observé) = 1 - (1 - p)<sup>n</sup>

Que donne la formule pour 100 paquets ? Garder en moyenne un paquet sur cent assure-t-il de voir chaque flux de cette taille ?

**Corrigé.** Pour 100 paquets, 1 - 0,99<sup>100</sup> vaut environ 63,4 %. Avec 901 paquets, on atteint environ 99,988 %. Sur les 99 souris, on en verra en moyenne 99 × 0,01 = 0,99 par minute si le scénario se répète.

## Après suppression des doublons

Même en supprimant les doublons, les souris manquées restent absentes. Supposons maintenant que la sonde enregistre exactement un paquet tous les cent. Parmi cent paquets consécutifs du même flux, elle en verra forcément un. La formule précédente cesse de s’appliquer car les sélections sont liées.

# Un classificateur qui réussit 99 fois sur 100

Un routeur doit repérer les gros flux dès le premier paquet pour les répartir entre plusieurs liaisons. On appelle long tout flux de plus de 100 paquets sur la minute. Pour évaluer un modèle, commençons par une règle qui répond toujours « court ».

![La règle classe bien 99 flux sur 100, mais seuls 99 paquets sur 1 000 appartiennent à un flux bien classé.](flux_deux_scores_fr.svg)

## Compter les bonnes décisions

Retrouvons les 99 souris et l’éléphant. Calculez la proportion de flux bien classés. Donnez ensuite à chaque décision un poids égal au nombre de paquets du flux. Enfin, calculez le rappel des gros flux, la part des gros flux effectivement repérés.

**Corrigé.** La règle classe correctement 99 flux sur 100, soit 99 %. Ces décisions couvrent 99 des 1 000 paquets, soit 9,9 %. Le seul gros flux est manqué. Le rappel vaut donc 0 sur 1. Une seule minute ne suffit guère pour prévoir le rappel de demain.

## Ajouter une dimension peut-il aider ?

Supposons que les premiers paquets aient tous les mêmes caractéristiques observées. La machine à vecteurs de support (SVM) de la page 176 ajoute une coordonnée calculée à partir des entrées. Des entrées identiques donnent encore des points identiques. Où trouver de l’information nouvelle ?

Attendre une seconde permettrait de compter les arrivées. Il faudrait alors mesurer ce que coûte la seconde perdue avant de prendre la décision.

# Le test a-t-il déjà vu ce flux ?

Pour entraîner un modèle à reconnaître de nouvelles communications, une équipe répartit les paquets au hasard entre apprentissage et test. Chaque paquet a une chance sur deux d’aller dans chaque lot. Regardez ce qui arrive à trois flux fictifs.

![Un découpage par paquet partage les flux A et C entre les deux lots. Un découpage par identifiant les garde entiers.](flux_fuite_entre_lots_fr.svg)

## Chercher une fuite d’information

Un flux contient quatre paquets. Les affectations sont indépendantes. Quelle est la probabilité de retrouver cet identifiant dans les deux lots ? Un modèle qui mémorise les identifiants pourrait-il en tirer parti ?

**Corrigé.** Sur 16 affectations équiprobables, deux seulement mettent les quatre paquets ensemble. Dans les 14 autres, soit 87,5 % des cas, le modèle pourrait reconnaître en test un flux déjà étiqueté pendant l’apprentissage.

## Préparer une épreuve pour demain

Réservez une période ultérieure et séparez les flux entiers. Écartez les communications à cheval sur la coupure ou traitez-les à part. Construisez les entrées avec les seules informations disponibles à l’instant de la décision. Le volume final sert à établir la réponse attendue.

Comparez le modèle à la règle « toujours court » sur les mêmes flux. Publiez le rappel, le nombre de fausses alertes et la part des paquets des flux manqués. Quel coût attribueriez-vous à chaque erreur ?
