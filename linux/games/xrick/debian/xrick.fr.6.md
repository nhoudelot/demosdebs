% xrick(6) Version 021212 | Manuel utilisateur de xrick
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,BigOrno
% 2026-11-28

# NOM
**xrick** - clone du jeu de plates-formes Rick Dangerous

# SYNOPSIS
**xrick** [**-fullscreen**] [**-keys** *gauche*-*droite*-*haut*-*bas*-*tir*]
[**-map** *num*] [**-submap** *num*] [**-speed** *num*] [**-zoom** *num*]
[**-vol** *num*] [**-nosound**] [**-data** *chemin*]

**xrick** **-h** | **-help**

# DESCRIPTION
**xrick** est un clone de *Rick Dangerous*, le jeu de plates-formes sorti par
Core Design en 1989. Parcourez les cartes, évitez les pièges, tuez les
méchants... et restez en vie assez longtemps pour accomplir votre mission !

Rick peut tirer, poser des bâtons de dynamite, marcher, ramper, grimper, et
frapper les murs ou les méchants avec son bâton. Frapper un mur peut
déclencher un piège ou ouvrir une porte, mais il faut parfois de la dynamite
ou une balle. Rick commence avec six balles et six bâtons de dynamite,
indiqués par les icônes en haut de l'écran.

## Commandes
**Gauche**, **Z**
:   déplace Rick vers la gauche.

**Droite**, **X**
:   déplace Rick vers la droite.

**Haut**, **O**
:   saute ou grimpe.

**Bas**, **K**
:   s'accroupit ou descend.

**Espace**
:   tir.

En maintenant *tir*, appuyez sur *gauche* ou *droite* pour frapper avec le
bâton, sur *bas* pour poser un bâton de dynamite, et sur *haut* pour tirer une
balle. Les touches se redéfinissent avec l'option **-keys**.

## Autres touches
**P**
:   pause.

**E**
:   termine la partie en cours.

**Échap**
:   quitte le jeu.

**F1**
:   bascule entre plein écran et fenêtre.

**F2**, **F3**
:   réduit, agrandit le zoom (seulement en fenêtre).

**F4**
:   coupe le son.

**F5**, **F6**
:   baisse, monte le volume.

## Triches
**F7**
:   mode entraînement (toujours six balles, six bâtons, six vies).

**F8**
:   mode « invincible » : rien ne peut tuer Rick. À utiliser avec prudence :
    certains méchants doivent être tués, et un bloc de briques qui passe sur
    Rick le bloque.

**F9**
:   mode « expose » : affiche toutes les entités.

# OPTIONS
**-fullscreen**
:   Lance le jeu en plein écran. Par défaut, il s'ouvre dans une fenêtre.

**-h**, **-help**
:   Affiche l'aide sur la sortie d'erreur et quitte avec un code non nul.

**-keys** *gauche*-*droite*-*haut*-*bas*-*tir*
:   Remplace les touches par défaut. Chaque touche est un nom de la table des
    touches de SDL 1.2, par exemple **a** à **z**, **0** à **9**, **UP**,
    **DOWN**, **LEFT**, **RIGHT**, **SPACE**, **RETURN**, **TAB**, **LCTRL**,
    **RCTRL**, **LSHIFT**, **RSHIFT**, **LALT**, **RALT**, **KP0** à **KP9**,
    **F1** à **F15**, **INSERT**, **HOME**, **END**, **PAGEUP**,
    **PAGEDOWN**, ou un signe de ponctuation comme **COMMA**, **PERIOD**,
    **SLASH**, **SEMICOLON**. La liste complète se trouve dans
    */usr/share/doc/xrick/KeyCodes*.
    Exemple : **-keys LEFT-RIGHT-UP-DOWN-LCTRL**.

**-map** *num*
:   Commence au début de la carte *num* (1 à 4).

**-submap** *num*
:   Commence au début de la sous-carte *num* (1 à 47).

**-speed** *num*
:   Vitesse du jeu, de 1 (le plus rapide) à 100 (le plus lent). La valeur par
    défaut est 75.

**-zoom** *num*
:   Facteur de zoom de la fenêtre, de 1 à 4. La valeur par défaut est 2.

**-vol** *num*
:   Volume sonore, de 1 à 10. La valeur par défaut est 10 (le maximum).

**-nosound**
:   Désactive le son.

**-data** *chemin*
:   Utilise une autre archive (ou un autre dossier) de données à la place de
    */usr/share/games/xrick/data.zip*.

# FICHIERS
*/usr/share/games/xrick/data.zip*
:   l'archive des sons du jeu.

*/usr/share/doc/xrick/KeyCodes*
:   les noms de touches acceptés par **-keys**.

xrick n'écrit aucun fichier.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
Site de xrick : <https://www.bigorno.net/xrick/>

# AUTEURS
xrick a été écrit par BigOrno <bigorno@bigorno.net>. Les graphismes, les
cartes et les sons sont ceux du jeu original Rick Dangerous de Core Design.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, d'après la page de manuel
originale de xrick, et relue par Nicolas HOUDELOT <nicolas@demosdebs.org>.
