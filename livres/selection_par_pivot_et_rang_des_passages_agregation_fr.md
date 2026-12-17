# Le troisième passage sans trier la liste

Reprenons les huit distances de la page 243. Le lecteur veut maintenant les trois passages les plus proches. Pour savoir lesquels retenir, il suffit de trouver la troisième distance, puis de garder tout ce qui ne la dépasse pas. Les huit valeurs sont distinctes.

## 1   Faites un premier partage

Choisissez E comme pivot. Comparez chacune des sept autres distances à celle de E. Écrivez les lettres des deux groupes dans l’ordre où vous les rencontrez. Ne triez aucun groupe.

![Les huit distances de la page 243. Le pivot E vaut 0,28. Les valeurs plus petites vont à gauche, les plus grandes à droite.](partager_huit_distances_autour_d_un_pivot_fr.svg)

Quel est le rang de E dans la liste entière ? Quel groupe pouvez-vous oublier ? Continuez avec D comme pivot puis terminez la recherche. Combien de comparaisons avez-vous faites ?

## 2   Changez le rang demandé

On cherche maintenant la sixième distance. Après le premier partage autour de E, dans quel groupe la cherchez-vous ? Quel est son rang à l’intérieur de ce groupe ?

> Si le pivot a exactement m voisins plus petits, comment savoir si le rang cherché se trouve à gauche, au pivot ou à droite ?

## 3   Peut-on compter sur un bon partage ?

Imaginez que chaque pivot soit le plus petit élément restant et que l’on cherche le maximum. Comptez les comparaisons pour huit éléments. Que gagne-t-on en tirant le pivot au hasard ? Que peut-il encore arriver ?

D’après un texte public de modélisation de l’agrégation externe de mathématiques, option A, algorithme Find, pages 4 et 5. Les distances viennent du défi de la page 243.

# Le rang change quand on écarte un groupe

## Du troisième au sixième passage

Autour de E, les passages B, D et H sont plus proches. A, C, F et G sont plus loin. E occupe donc la quatrième place. Pour la troisième, concentrons-nous sur B, D et H. Comparé à D, seul B est plus proche et seul H est plus loin. D est deuxième et H troisième.

Nous avons fait sept comparaisons, puis deux. Les passages retenus sont B, D et H. Le calcul du seuil ne garantit pas en général que les passages soient déjà dans l’ordre de distance.

Pour la sixième place, on saute les trois plus petits et le pivot E. Il faut donc chercher la deuxième place parmi A, C, F et G. A vaut 0,34 et G vaut 0,41. F et C sont plus loin. La réponse est G.

## Pourquoi la méthode est exacte

Pour chercher le rang k, numérotons à partir de 1. Si m valeurs précèdent le pivot, son rang vaut m + 1. Si k ne dépasse pas m, la recherche continue à gauche au même rang. Si k vaut m + 1, on a terminé. Sinon il faut retrancher les m valeurs de gauche et le pivot pour chercher à droite.

$$k_{\mathrm{droite}}=k-(m+1)$$

Après chaque partage, le groupe conservé contient la réponse au rang indiqué et sa taille diminue. Cette propriété suffit pour justifier l’algorithme jusqu’au dernier candidat.

## Ce que change le hasard

Si l’on élimine un seul élément par tour en cherchant le maximum, il faut 7 + 6 + 5 + 4 + 3 + 2 + 1, soit 28 comparaisons. Tirer chaque pivot uniformément dans la liste restante rend cette succession peu probable. Elle reste possible.

Sur une liste de taille n, au moins la moitié des rangs permettent de conserver au plus les trois quarts de la liste. Il faut donc en moyenne au plus deux essais pour obtenir une telle réduction. Le coût moyen est borné par une somme géométrique.

$$2n\left(1+\frac{3}{4}+\left(\frac{3}{4}\right)^2+\cdots\right)=8n$$

> Le tournoi de la page 243 garantit son coût pour deux passages. Ici le rang est quelconque et la borne linéaire porte sur la moyenne des tirages.
