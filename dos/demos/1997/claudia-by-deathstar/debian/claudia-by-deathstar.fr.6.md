% claudia-by-deathstar(6) Claudia | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Deathstar
% 2026-12-05

# NOM
claudia-by-deathstar - lance la démo MS-DOS Claudia de Deathstar dans DOSBox-X

# SYNOPSIS
**claudia-by-deathstar** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Claudia** est une démo pour MS-DOS réalisée par le groupe italien
Deathstar, 1re de la compétition de démos PC de la Mekka & Symposium
1997. C'est la version finale, publiée après la party. Son moteur 3D,
N-Genius, dessine les mondes et le corps de Claudia dans un mode VESA
2.0 en 320x240 et en haute couleur. Sa musique est jouée par le MIDAS
Sound System.

Code 3D : CdS. Graphismes et code des images fixes : FrOYd. Modèles 3D
et animation : Asavaris. Code : pix. Musique : Ez, FrOYd.

**claudia-by-deathstar** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. La démo affiche d'abord les trois menus de configuration de
MIDAS : le lanceur y répond par le choix déjà sélectionné (Gravis
UltraSound, port 240h, 16-bit stereo) avec la commande **AUTOTYPE** de
DOSBox-X. DOSBox-X se ferme à la fin de la démo.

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
    **CLAUDIA** pour la lancer, puis appuyez sur **Entrée** dans chaque
    menu de configuration de MIDAS. **CLAUDIA /SUXXX** émule le mode
    vidéo par logiciel, en 640x480.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/claudia-by-deathstar/CLAUDIA.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur DOS/32A.

*/usr/share/claudia-by-deathstar/CLAUDIA.DAT*, */usr/share/claudia-by-deathstar/CLAUDIA.S3M*
:   Les données et la musique de la démo.

*/usr/share/claudia-by-deathstar/claudia-by-deathstar.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/claudia-by-deathstar/CLAUDIA.NFO*
:   Le texte publié avec la démo : son histoire, son moteur et la
    solution des problèmes de mode vidéo.

# INFOS
https://www.pouet.net/prod.php?which=1604

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Deathstar. This product uses DOS/32 Advanced
DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
