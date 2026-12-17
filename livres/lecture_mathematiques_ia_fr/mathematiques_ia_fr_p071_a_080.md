# Lire les mathématiques de l’IA · pages 71 à 80

## Page 71

**Fabriquer une couche cachée**

[← Page précédente](mathematiques_ia_fr_p061_a_070.md#page-70)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-72)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 71 · Fabriquer une couche cachée](pages/mathematiques_ia_fr_p071.webp)](pages/mathematiques_ia_fr_p071.webp)

<details>
<summary>Deux neurones identiques apportent-ils deux informations ?</summary>

Avec les mêmes entrées, poids et biais, leurs sorties coïncident. On peut additionner leurs poids dans la couche linéaire suivante.

</details>

[← Page précédente](mathematiques_ia_fr_p061_a_070.md#page-70)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-72)

---

## Page 72

**Du désaccord à la perte**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-71)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-73)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 72 · Du désaccord à la perte](pages/mathematiques_ia_fr_p072.webp)](pages/mathematiques_ia_fr_p072.webp)

<details>
<summary>Une petite erreur moyenne signée suffit-elle ?</summary>

Les erreurs +5 et −5 donnent zéro en moyenne et une erreur absolue moyenne de 5.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-71)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-73)

---

## Page 73

**Dans quel sens déplacer le poids ?**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-72)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-74)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 73 · Dans quel sens déplacer le poids ?](pages/mathematiques_ia_fr_p073.webp)](pages/mathematiques_ia_fr_p073.webp)

<details>
<summary>Et si la dérivée par rapport au poids valait zéro ?</summary>

Le pas de gradient laisse ce poids inchangé. Il peut s’agir d’un plateau, d’un minimum ou d’un autre point stationnaire.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-72)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-74)

---

## Page 74

**Q16 · Rétropropagation : lire les dérivées par étapes**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-73)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-75)

[Corrigé de Q16](mathematiques_ia_fr_p291_a_300.md#page-292) · [Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284)

[![Page 74 · Q16 · Rétropropagation : lire les dérivées par étapes](pages/mathematiques_ia_fr_p074.webp)](pages/mathematiques_ia_fr_p074.webp)

<details>
<summary>Que devient le gradient si un facteur du chemin est nul ?</summary>

Le produit le long de ce chemin s’annule. Une autre branche du calcul peut encore apporter une dérivée non nulle.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-73)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-75)

---

## Page 75

**Construire un moteur de dérivation miniature**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-74)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-76)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 75 · Construire un moteur de dérivation miniature](pages/mathematiques_ia_fr_p075.webp)](pages/mathematiques_ia_fr_p075.webp)

<details>
<summary>Et si la même variable servait deux fois ?</summary>

Les contributions s’ajoutent. Pour y = x + x, la dérivée vaut 2. Écraser l’une des deux contributions donnerait 1.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-74)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-76)

---

## Page 76

**Apprendre sur les quatre cas**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-75)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-77)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 76 · Apprendre sur les quatre cas](pages/mathematiques_ia_fr_p076.webp)](pages/mathematiques_ia_fr_p076.webp)

<details>
<summary>Une droite sépare-t-elle les classes du ou exclusif ?</summary>

Les milieux des deux diagonales du carré coïncident. Une séparation affine stricte placerait ce point des deux côtés.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-75)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-77)

---

## Page 77

**Le réseau résiste-t-il à un changement d’unité ?**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-76)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-78)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284) · [Notebook Python](../tp_neurone_et_apprentissage_fr.ipynb)

[![Page 77 · Le réseau résiste-t-il à un changement d’unité ?](pages/mathematiques_ia_fr_p077.webp)](pages/mathematiques_ia_fr_p077.webp)

<details>
<summary>Changer d’unité conserve-t-il la sortie à poids fixes ?</summary>

Multiplier une entrée par 1 000 multiplie sa contribution par 1 000. Diviser le poids associé par 1 000 restaure le score.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-76)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-78)

---

## Page 78

**Le risque de Bayes, pas à pas**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-77)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-79)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284)

[![Page 78 · Le risque de Bayes, pas à pas](pages/mathematiques_ia_fr_p078.webp)](pages/mathematiques_ia_fr_p078.webp)

<details>
<summary>Et si les deux erreurs ne coûtaient pas le même prix ?</summary>

Comparez les coûts moyens conditionnels. Choisir la classe la plus probable minimise le nombre d’erreurs quand les erreurs coûtent autant.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-77)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-79)

---

## Page 79

**Mêmes corrélations, 32,63 points d’écart**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-78)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-80)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284)

[![Page 79 · Mêmes corrélations, 32,63 points d’écart](pages/mathematiques_ia_fr_p079.webp)](pages/mathematiques_ia_fr_p079.webp)

<details>
<summary>Deux corrélations égales imposent-elles le même risque ?</summary>

Elles ne fixent pas la distribution des classes pour chaque entrée. C’est cette distribution qui détermine le risque de Bayes.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-78)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p071_a_080.md#page-80)

---

## Page 80

**94,2 % de réussite et aucune alerte**

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-79)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p081_a_090.md#page-81)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-284)

[![Page 80 · 94,2 % de réussite et aucune alerte](pages/mathematiques_ia_fr_p080.webp)](pages/mathematiques_ia_fr_p080.webp)

<details>
<summary>Peut-on réussir souvent en manquant tous les incidents ?</summary>

Avec 58 congestions sur 1 000, garder le silence donne 94,2 % d’exactitude et un rappel nul.

</details>

[← Page précédente](mathematiques_ia_fr_p071_a_080.md#page-79)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p081_a_090.md#page-81)

---
