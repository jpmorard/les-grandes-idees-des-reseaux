# Loi de Zipf et distribution des tokens

[TP](tp_zipf_et_tokens_fr.ipynb)

Pour un corpus fixé, trier les fréquences empiriques par rang r. Une loi de Zipf idéalisée donne $$p_r=r^{-s}/\sum_{j=1}^V j^{-s}.$$ Sur un graphique log-log, la pente idéale vaut -s. Une droite approximative ne prouve pas une loi de puissance ; la taille du corpus, le tokenizer et la langue influencent les fréquences. Comparer caractères, octets et tokens sur les mêmes textes ; séparer les corpus d'apprentissage et de test. L'entropie H=-Σp log p mesure l'incertitude marginale, non la perplexité conditionnelle d'un LLM. Les tokens rares ne sont pas nécessairement les actions rares d'un agent : mesurer aussi la fréquence des appels d'outils et les échecs par catégorie. [Source Cohen](https://github.com/jpmorard/Substack/blob/main/DSUnpacked/ZipfsLaw_charactersTokens.ipynb).
