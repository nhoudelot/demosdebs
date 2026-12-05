% robotnik-by-rage(6) Robotnik | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rage
% 2026-12-05

# NOM
robotnik-by-rage - lance la démo MS-DOS Robotnik de Rage dans DOSBox-X

# SYNOPSIS
**robotnik-by-rage** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Robotnik**, « punish your machine », est une démo pour MS-DOS réalisée
par le groupe suédois Rage pour The Gathering 1997, à Hamar (Norvège)
du 26 au 31 mars 1997, où elle a fini 2e de la compétition de démos PC.
Ses parties 3D utilisent le moteur vectoriel de Digimatic, et sa
musique est jouée par le MIDAS Sound System.

Code : Moons, Digimatic, Nadir. Musique : Fajser. Graphismes : Foxx.

**robotnik-by-rage** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. Dans DOSBox-X, le MIDAS Sound System ne parvient en général pas
à se synchroniser sur le rafraîchissement de l'écran, et la démo attend
une touche après un avertissement : le lanceur appuie sur Espace avec
la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à la fin de la
démo.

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
    **ROBOTNIK** pour la lancer, ou **ROBOTNIK /h** pour afficher ses
    propres options (**/i** pour l'intro seule, **/d** pour la démo
    seule, **/s**_n_ pour commencer à la position _n_, **/m** pour la
    configuration du son de MIDAS).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/robotnik-by-rage/ROBOTNIK.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données et l'extendeur
    DOS/32A.

*/usr/share/robotnik-by-rage/robotnik-by-rage.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/robotnik-by-rage/ROBOTNIK.NFO*
:   Le texte publié avec la démo, avec les crédits de chaque partie.

# INFOS
https://www.pouet.net/prod.php?which=81

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Rage. This product uses DOS/32 Advanced DOS
Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
