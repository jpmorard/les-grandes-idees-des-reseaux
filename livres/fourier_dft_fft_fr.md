# Fourier discret : du signal au spectre

[Notebook associé](tp_fourier_dft_fft_fr.ipynb)

## Prédire avant de calculer
Pour N échantillons espacés de 1/f_s, la DFT est
$$X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x_n=N^{-1}\sum_k X_k e^{2\pi i kn/N}.$$
Les fréquences sont espacées de f_s/N ; au-delà de Nyquist les fréquences se replient. La FFT calcule la même DFT en O(N log N) pour les algorithmes usuels, contre O(N²) directement. Une fenêtre finie provoque de la fuite spectrale si la fréquence n'est pas alignée sur un bin. Une fenêtre de Hann réduit certains lobes au prix d'une résolution effective différente. Le zero-padding densifie la grille sans améliorer la résolution physique.

## Application
En OFDM, l'IFFT synthétise des sous-porteuses orthogonales ; la FFT les sépare si les hypothèses de synchronisation et de canal sont satisfaites. Le préfixe cyclique aide à traiter la convolution du canal sous certaines conditions. Vérifier Parseval avec la convention ci-dessus : somme |x|² = somme |X|²/N.

[Documentation NumPy FFT](https://numpy.org/doc/stable/reference/routines.fft.html)

## Vérifier et expliquer
Formuler une prédiction avant l'exécution, puis expliquer les écarts et les hypothèses. Les expériences sont synthétiques.
