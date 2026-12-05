% astral-blur-by-tbl(6) Astral Blur | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-12-05

# NOM
astral-blur-by-tbl - lance la démo MS-DOS Astral Blur de The Black Lotus dans DOSBox-X

# SYNOPSIS
**astral-blur-by-tbl** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Astral Blur** est une démo pour MS-DOS réalisée par The Black Lotus
pour The Gathering 1997, à Hamar (Norvège) en mars 1997, où elle a fini
3e de la compétition de démos PC. Elle tourne dans un mode VESA 320x200
en haute couleur, avec la musique sur la Gravis UltraSound ou la Sound
Blaster.

The Black Lotus : Nix, Jace, Balance, Wox, Louie, Danny, Lowlife,
Azazel.

**astral-blur-by-tbl** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. Après avoir vérifié les modes VESA, la démo demande d'appuyer
sur une touche pour continuer le chargement : le lanceur appuie sur
Espace avec la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à la
fin de la démo.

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
    **ASTRAL** pour la lancer, puis appuyez sur une touche à l'invite,
    ou **ASTRAL /H** pour afficher ses propres options (**/S** pour la
    Sound Blaster, **/N** sans son).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/astral-blur-by-tbl/ASTRAL.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/astral-blur-by-tbl/astral-blur-by-tbl.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=1

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par The Black Lotus.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
