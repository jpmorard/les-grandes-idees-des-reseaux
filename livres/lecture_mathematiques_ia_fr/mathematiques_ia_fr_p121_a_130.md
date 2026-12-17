# Lire les mathématiques de l’IA · pages 121 à 130

## Page 121

**Les poids tiennent-ils en mémoire ?**

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-120)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-122)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 121 · Les poids tiennent-ils en mémoire ?](pages/mathematiques_ia_fr_p121.webp)](pages/mathematiques_ia_fr_p121.webp)

<details>
<summary>Les poids sont-ils les seuls octets à prévoir ?</summary>

Ajoutez notamment le cache, les activations temporaires et la mémoire de fonctionnement. Les poids seuls donnent un plancher dans ce calcul.

</details>

[← Page précédente](mathematiques_ia_fr_p111_a_120.md#page-120)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-122)

---

## Page 122

**Combien d’opérations pour une couche ?**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-121)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-123)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 122 · Combien d’opérations pour une couche ?](pages/mathematiques_ia_fr_p122.webp)](pages/mathematiques_ia_fr_p122.webp)

<details>
<summary>Compter les produits suffit-il pour prédire la durée ?</summary>

Les lectures mémoire et le parallélisme influencent la durée. Mesurez sur le matériel visé à taille de lot fixée.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-121)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-123)

---

## Page 123

**Pourquoi le contexte occupe de la mémoire**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-122)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-124)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 123 · Pourquoi le contexte occupe de la mémoire](pages/mathematiques_ia_fr_p123.webp)](pages/mathematiques_ia_fr_p123.webp)

<details>
<summary>Et si la longueur du contexte doublait ?</summary>

Avec des clés et valeurs conservées pour chaque jeton et un format fixe, leur volume double. Les poids du modèle restent inchangés.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-122)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-124)

---

## Page 124

**Attendre le premier mot ou la réponse entière**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-123)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-125)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 124 · Attendre le premier mot ou la réponse entière](pages/mathematiques_ia_fr_p124.webp)](pages/mathematiques_ia_fr_p124.webp)

<details>
<summary>Peut-on accélérer le premier mot sans accélérer la suite ?</summary>

Oui. Le traitement initial du contexte et la génération pas à pas ont des coûts distincts. Mesurez les deux délais.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-123)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-125)

---

## Page 125

**Du jeton aux octets**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-124)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-126)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 125 · Du jeton aux octets](pages/mathematiques_ia_fr_p125.webp)](pages/mathematiques_ia_fr_p125.webp)

<details>
<summary>Et si les valeurs occupaient quatre octets au lieu de deux ?</summary>

À nombre de valeurs constant, la mémoire utile double. Les frais fixes éventuels ne suivent pas forcément cette proportion.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-124)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-126)

---

## Page 126

**Combien de têtes faut-il compter ?**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-125)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-127)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 126 · Combien de têtes faut-il compter ?](pages/mathematiques_ia_fr_p126.webp)](pages/mathematiques_ia_fr_p126.webp)

<details>
<summary>Faut-il compter toutes les têtes de requête dans le cache ?</summary>

Quand plusieurs requêtes partagent leurs clés et valeurs, comptez les têtes de clés et de valeurs effectivement stockées.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-125)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-127)

---

## Page 127

**Une conversation de 8 192 jetons**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-126)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-128)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 127 · Une conversation de 8 192 jetons](pages/mathematiques_ia_fr_p127.webp)](pages/mathematiques_ia_fr_p127.webp)

<details>
<summary>Deux conversations de même durée occupent-elles autant ?</summary>

Le volume dépend du nombre de jetons conservés et du format des valeurs. Le temps écoulé ne fixe aucun des deux.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-126)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-128)

---

## Page 128

**Des blocs pour des longueurs variables**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-127)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-129)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 128 · Des blocs pour des longueurs variables](pages/mathematiques_ia_fr_p128.webp)](pages/mathematiques_ia_fr_p128.webp)

<details>
<summary>Et si le dernier bloc était presque vide ?</summary>

Un bloc alloué reste réservé malgré les cases inutilisées. Comptez les blocs en arrondissant chaque besoin au supérieur.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-127)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-129)

---

## Page 129

**Un préfixe commun à quatre lecteurs**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-128)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-130)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 129 · Un préfixe commun à quatre lecteurs](pages/mathematiques_ia_fr_p129.webp)](pages/mathematiques_ia_fr_p129.webp)

<details>
<summary>Des préfixes visuellement proches sont-ils interchangeables ?</summary>

Il faut vérifier les mêmes jetons, positions, paramètres et conditions de calcul. Une ressemblance de texte ne garantit pas les mêmes états.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-128)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p121_a_130.md#page-130)

---

## Page 130

**Garder, transférer ou recalculer ?**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-129)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-131)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 130 · Garder, transférer ou recalculer ?](pages/mathematiques_ia_fr_p130.webp)](pages/mathematiques_ia_fr_p130.webp)

<details>
<summary>Et si le transfert prenait plus de temps que le recalcul ?</summary>

Sur le seul critère de durée, recalculer est préférable si les deux options sont réalisables et donnent les mêmes valeurs.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-129)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-131)

---
