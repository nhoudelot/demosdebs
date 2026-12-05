% babylon-by-psychicmonks(6) Babylon | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Monks
% 2026-12-05

# NOM
babylon-by-psychicmonks - lance la démo MS-DOS Babylon de Psychic Monks dans DOSBox-X

# SYNOPSIS
**babylon-by-psychicmonks** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Babylon** est une démo pour MS-DOS réalisée par le groupe
nord-américain Psychic Monks, d'abord prévue pour la NAID 1996 et
présentée à l'Assembly 1996, le 16 août 1996. Elle montre un paysage en
voxels, un tunnel en voxels, une comète, des textures récursives et des
objets en environment mapping, avec un poème de Solstice. La musique
est jouée sur une Gravis UltraSound.

Code et musique : Necros. Moteur 3D et poésie : Solstice. Code
supplémentaire : Likuid Krystal, Pelusa (lecteur de musique, tunnel en
voxels), Ior. Graphismes : Iv et Aahz de Carcass.

**babylon-by-psychicmonks** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée sur le port 240h. Le processeur tourne à une
vitesse fixe (22000 cycles, cœur full) : certaines parties ne
fonctionnent pas correctement avec une émulation plus rapide. DOSBox-X
se ferme à la fin de la démo.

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
    **BABYLON** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/babylon-by-psychicmonks/BABYLON.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur DOS/32A.

*/usr/share/babylon-by-psychicmonks/PM.DAT*, */usr/share/babylon-by-psychicmonks/BABYLON.S3M*
:   Les données et la musique de la démo.

*/usr/share/babylon-by-psychicmonks/babylon-by-psychicmonks.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/babylon-by-psychicmonks/BABYLON.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=3627

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Psychic Monks. This product uses DOS/32
Advanced DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
