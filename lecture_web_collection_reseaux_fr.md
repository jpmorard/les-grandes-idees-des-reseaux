# Lecture web des Grandes Idées des Réseaux

Le fichier [index.html](index.html) ouvre la bibliothèque. Depuis GitHub, téléchargez le dépôt et décompressez-le avant d’ouvrir ce fichier. Gardez les dossiers ensemble. La lecture, la recherche et les signets fonctionnent sans connexion. Les ressources externes nécessitent Internet.

[![Accueil de la bibliothèque des six volumes](assets/lecture_collection_reseaux_fr_accueil.png)](index.html)

## Lire et retrouver un passage

- Cliquez sur une couverture pour ouvrir le sommaire du volume. La liste donne le titre complet, le public et le nombre de pages.
- Appuyez sur `/` pour chercher dans la collection. Le champ du sommaire limite la recherche au livre ouvert. Une recherche par numéro utilise la position dans le PDF, couverture comprise.
- Utilisez les flèches gauche et droite pour tourner les pages. Le mode **Lecture** adapte le texte à l’écran. Le mode **Fac-similé** reproduit la page du PDF et ses liens. Cliquez sur un dessin pour l’agrandir.
- Les signets, le thème et la dernière page lue restent dans le navigateur. Les adresses contiennent l’identifiant du livre et la page, par exemple `#v=maths&p=195`. Le lecteur accepte aussi les anciennes adresses du guide.
- Certaines archives, équations et grilles complexes restent illustrées pour préserver leur mise en page. En cas de doute, vérifiez le passage dans le PDF.

[![Lecture d’une leçon avec prérequis](assets/lecture_collection_reseaux_fr_lecon.png)](livres/lecture_collection_fr/index.html#v=maths&p=195)

## Régénérer et contrôler le lecteur

Depuis la racine du dépôt, utilisez Python 3.13 avec PyMuPDF 1.26.7, Pillow 12.0.0 et latex2mathml 3.78.1. Pour le contrôle dans Chromium, installez aussi Playwright et son navigateur Chromium.

```sh
python3 tools/assembler_lecture_en_ligne_mathematiques_ia_fr.py --write
python3 tools/verifier_lecture_en_ligne_mathematiques_ia_fr.py --navigateur
```

La première commande prend les six PDF répertoriés dans le catalogue et les sources pédagogiques du guide. Elle produit le lecteur de la collection et les cahiers du guide. Sans `--write`, elle vérifie que les fichiers sont à jour. L’option `--recalcul` reconstruit aussi les images. Les deux inventaires d’empreintes protègent les sorties modifiées manuellement.

La seconde commande contrôle les pages, les renvois, les équations et les parcours de navigation. Pour servir le site sur un hébergement statique, conservez l’arborescence du dépôt public avec son fichier d’entrée et le dossier `livres`. Aucune compilation ne s’exécute chez le lecteur.
