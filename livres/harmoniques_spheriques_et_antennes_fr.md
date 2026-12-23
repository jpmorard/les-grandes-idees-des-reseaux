# Harmoniques sphériques et diagrammes d'antennes

[Notebook associé](tp_harmoniques_spheriques_et_antennes_fr.ipynb)

## Prédire avant de calculer
Sur une sphère unité, θ est la colatitude et φ l'azimut. La mesure de surface est dΩ=sinθ dθ dφ. Les harmoniques sphériques complexes forment une base orthonormée de L²(S²) :
$$f=\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}c_{\ell m}Y_\ell^m,\qquad c_{\ell m}=\int_{S^2} f\,\overline{Y_\ell^m}\,d\Omega.$$
Jusqu'au degré L, il y a (L+1)² coefficients. Une rotation mélange les coefficients d'un même degré sans mélanger les degrés.

## Application radio
Pour un diagramme de puissance non négatif P, la directivité vaut D=4πP/∫P dΩ. Son maximum est la directivité maximale. Le gain inclut le rendement. Pour P=cos²θ, l'intégrale vaut 4π/3 et la directivité maximale vaut 3 (4,77 dBi). Ce diagramme scalaire synthétique n'est pas le champ vectoriel d'une antenne réelle. Une reconstruction tronquée peut produire des valeurs négatives ; vérifier la normalisation et les lobes.

Les harmoniques servent aussi à représenter les variations directionnelles de couleur en rendu 3D et dans certains réseaux équivariants. Elles ne décrivent pas à elles seules la polarisation.

[Référence NIST](https://dlmf.nist.gov/14.30) · [Gaussian Splatting](https://arxiv.org/abs/2308.04079)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
