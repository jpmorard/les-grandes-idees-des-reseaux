# Authentification statistique des images générées par IA

Complément au volume agents IA. L'audit [JAOC](https://github.com/britishlionsroar/britishlionsroar.github.io/blob/main/jaoc-ai-image-claim-audit.html) inspire la question méthodologique de la reproductibilité et de la provenance ; ses conclusions particulières ne sont pas reprises ni validées.

## Détection et décision
Un détecteur produit un score s(x). Pour un seuil t, déclarer synthétique si s(x)≥t. La sensibilité TPR=P(test positif|synthétique) et le taux de faux positifs FPR=P(test positif|authentique) définissent la courbe ROC. L'AUC mesure la capacité de classement, pas la calibration. Pour une prévalence π, la valeur prédictive positive est
$$P(\mathrm{synthétique} | +)=\frac{\pi\,TPR}{\pi\,TPR+(1-\pi)FPR}.$$
Avec π=1 %, TPR=90 % et FPR=5 %, elle vaut environ 15,4 %. Un score élevé ne constitue donc pas une preuve certaine.

## Indices et provenance
Les spectres de Fourier, résidus de bruit et artefacts de génération peuvent fournir des indices statistiques. Leur présence n'est pas spécifique à tous les générateurs ; compression, redimensionnement et traitement photographique peuvent modifier ces indices. EXIF peut être absent ou modifié. Une signature de provenance C2PA vérifiable peut attester certaines déclarations et l'intégrité des données liées, sous hypothèses de confiance ; elle ne garantit pas la vérité de la scène. L'absence de manifeste ne prouve pas une génération artificielle.

## Protocole reproductible
Conserver les originaux et leurs empreintes, documenter transformations, versions des détecteurs et seuils. Séparer les images sources et leurs dérivés entre entraînement et test. Évaluer sur des générateurs réservés, plusieurs niveaux JPEG et des photographies traitées. Rapporter ROC, précision-rappel, calibration et intervalles d'incertitude. Autoriser une décision indéterminée lorsque les preuves sont insuffisantes. Pour un agent IA, distinguer score du détecteur, provenance vérifiée et conclusion ; ne pas convertir automatiquement une suspicion en accusation.

## Références techniques
- [C2PA — spécifications](https://c2pa.org/specifications/)
- [CNN-generated images are surprisingly easy to spot... for now](https://arxiv.org/abs/1912.11035)
- [Towards Universal Fake Image Detectors](https://arxiv.org/abs/2302.10174)

Ces références sont proposées pour approfondissement ; aucun benchmark réel n'est réalisé ici.
