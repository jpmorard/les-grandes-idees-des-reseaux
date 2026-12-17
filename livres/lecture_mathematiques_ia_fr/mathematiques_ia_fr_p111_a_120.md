# Lire les mathématiques de l’IA · pages 111 à 120

## Page 111

**Pourquoi diviser le score ?**

[← Page précédente](mathematiques_ia_fr_p101_a_110.md#page-110)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-112)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_attention_causale_fr.ipynb)

[![Page 111 · Pourquoi diviser le score ?](pages/mathematiques_ia_fr_p111.webp)](pages/mathematiques_ia_fr_p111.webp)

<details>
<summary>Et si toutes les coordonnées du produit étaient corrélées ?</summary>

La variance d’une somme inclut les covariances. Le facteur en racine de la dimension peut alors mal compenser sa croissance.

</details>

[← Page précédente](mathematiques_ia_fr_p101_a_110.md#page-110)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-112)

---

## Page 112

**Interdire de regarder la suite**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-111)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-113)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_attention_causale_fr.ipynb)

[![Page 112 · Interdire de regarder la suite](pages/mathematiques_ia_fr_p112.webp)](pages/mathematiques_ia_fr_p112.webp)

<details>
<summary>Un score futur égal à zéro suffit-il pour le masquer ?</summary>

Avant la softmax, exp(0) vaut 1. Il faut exclure la clé interdite de la normalisation pour lui donner un poids nul.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-111)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-113)

---

## Page 113

**Calculer toute une tête à la main**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-112)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-114)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_attention_causale_fr.ipynb)

[![Page 113 · Calculer toute une tête à la main](pages/mathematiques_ia_fr_p113.webp)](pages/mathematiques_ia_fr_p113.webp)

<details>
<summary>Et si toutes les clés étaient masquées ?</summary>

Il n’y a plus de terme à normaliser. Il faut éviter ce cas ou définir explicitement la sortie pour cette ligne.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-112)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-114)

---

## Page 114

**Plusieurs têtes dans un même bloc**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-113)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-115)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_attention_causale_fr.ipynb)

[![Page 114 · Plusieurs têtes dans un même bloc](pages/mathematiques_ia_fr_p114.webp)](pages/mathematiques_ia_fr_p114.webp)

<details>
<summary>Deux têtes peuvent-elles apprendre la même chose ?</summary>

Avec les mêmes projections et le même masque, elles produisent la même sortie. Leur nombre ne garantit pas la diversité.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-113)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-115)

---

## Page 115

**La position et le sens des poids**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-114)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-116)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_attention_causale_fr.ipynb)

[![Page 115 · La position et le sens des poids](pages/mathematiques_ia_fr_p115.webp)](pages/mathematiques_ia_fr_p115.webp)

<details>
<summary>Et si l’on permutait les paires clé-valeur ensemble ?</summary>

À requête fixe, sans effet de position et avec les mêmes accès, la somme pondérée est inchangée. Les termes sont réordonnés.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-114)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-116)

---

## Page 116

**La température d’un LLM : changer le tirage**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-115)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-117)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285)

[![Page 116 · La température d’un LLM : changer le tirage](pages/mathematiques_ia_fr_p116.webp)](pages/mathematiques_ia_fr_p116.webp)

<details>
<summary>Une température plus basse change-t-elle le premier choix ?</summary>

Diviser les scores par un même nombre positif préserve leur ordre. Les probabilités de tirage changent si les scores diffèrent.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-115)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-117)

---

## Page 117

**À quel moment connaît-on le mot suivant ?**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-116)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-118)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_decodage_avec_cache_fr.ipynb)

[![Page 117 · À quel moment connaît-on le mot suivant ?](pages/mathematiques_ia_fr_p117.webp)](pages/mathematiques_ia_fr_p117.webp)

<details>
<summary>Et si l’on donnait la réponse à l’entrée du décodeur ?</summary>

Le décodeur pourrait recopier la cible. Décalez les entrées et masquez les positions futures.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-116)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-118)

---

## Page 118

**Que peut-on réutiliser ?**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-117)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-119)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_decodage_avec_cache_fr.ipynb)

[![Page 118 · Que peut-on réutiliser ?](pages/mathematiques_ia_fr_p118.webp)](pages/mathematiques_ia_fr_p118.webp)

<details>
<summary>Et si un jeton du préfixe changeait ?</summary>

Les représentations à partir de cette position peuvent changer. Le cache antérieur à la modification reste réutilisable en calcul causal inchangé.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-117)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-119)

---

## Page 119

**Deux requêtes pour cinq clés**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-118)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-120)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_decodage_avec_cache_fr.ipynb)

[![Page 119 · Deux requêtes pour cinq clés](pages/mathematiques_ia_fr_p119.webp)](pages/mathematiques_ia_fr_p119.webp)

<details>
<summary>Le même masque suffit-il pour deux requêtes successives ?</summary>

La seconde peut avoir accès à une clé de plus. Comparez les positions absolues de chaque requête et de chaque clé.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-118)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p111_a_120.md#page-120)

---

## Page 120

**Vérifier le cache avant de mesurer sa vitesse**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-119)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-121)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_decodage_avec_cache_fr.ipynb)

[![Page 120 · Vérifier le cache avant de mesurer sa vitesse](pages/mathematiques_ia_fr_p120.webp)](pages/mathematiques_ia_fr_p120.webp)

<details>
<summary>Un calcul plus rapide donne-t-il la même réponse ?</summary>

Comparez les sorties numériques sur les mêmes entrées avant de chronométrer. Deux scores presque égaux peuvent changer le premier choix.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-119)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-121)

---
