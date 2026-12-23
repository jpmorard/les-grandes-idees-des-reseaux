# Interférences, battements et Doppler

[Notebook associé](tp_interferences_et_battements_fr.ipynb)

## Prédire avant de calculer
Deux sinusoïdes d'amplitude identique se superposent :
$$\cos(2\pi f_1t)+\cos(2\pi f_2t)=2\cos(\pi(f_1-f_2)t)\cos(\pi(f_1+f_2)t).$$
L'enveloppe absolue présente des maxima espacés de 1/|f1-f2|. La fréquence de battement est donc |f1-f2|, bien que le cosinus signé de modulation ait une fréquence moitié. Pour des amplitudes différentes, les extrema de l'enveloppe valent A1+A2 et |A1-A2|.

## Application radio
Des trajets cohérents s'additionnent en amplitude complexe avant le calcul de puissance. Deux amplitudes unitaires de déphasage φ donnent |1+exp(iφ)|²=2+2cosφ. Pour des signaux incohérents, les puissances moyennes peuvent s'additionner si le terme croisé moyen est nul. Le Doppler non relativiste vaut approximativement v_r f_c/c avec une convention de signe explicite. Une différence de Doppler entre trajets peut faire varier le canal dans le temps. Ne pas confondre battement, interférence co-canal et bruit.

[Prérequis : Fourier discret](fourier_dft_fft_fr.md)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
