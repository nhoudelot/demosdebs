% solstice-by-valhalla(6) Solstice | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Valhalla
% 2026-12-04

# NOM
solstice-by-valhalla - lance la démo MS-DOS Solstice de Valhalla dans DOSBox-X

# SYNOPSIS
**solstice-by-valhalla** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Solstice** est une démo pour MS-DOS réalisée par le groupe britannique
Valhalla, publiée le 14 novembre 1995, gagnante de la compétition de
démos PC de la Wired 1995. La musique est jouée par le MIDAS Sound
System.

Code : Sandman. Musique : Big Jim. Graphismes : Sandman, Dambuster,
Vision FX.

**solstice-by-valhalla** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. La démo affiche d'abord la configuration du MIDAS Sound System
(carte son, port, mode de sortie) : le lanceur valide Gravis
UltraSound, 240h et 16 bits stéréo avec la commande **AUTOTYPE** de
DOSBox-X. DOSBox-X se ferme à la fin
de la démo.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer. Tapez
    **SOLSTICE** pour la lancer (ou **SOLSTICE rgbfix** pour supprimer
    les bandes des effets en couleurs 16 bits, plus lent), puis
    **Entrée** dans les trois menus de configuration.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/solstice-by-valhalla/SOLSTICE.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/solstice-by-valhalla/SOLSTICE.DAT*, */usr/share/solstice-by-valhalla/SOLSTICE.MOO*
:   Les données et la musique de la démo.

*/usr/share/solstice-by-valhalla/solstice-by-valhalla.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/solstice-by-valhalla/README.TXT*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=106

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Valhalla.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
