% gasoline-by-recreation(6) Gasoline | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Recreation
% 2026-12-05

# NOM
gasoline-by-recreation - lance la démo MS-DOS Gasoline de Recreation dans DOSBox-X

# SYNOPSIS
**gasoline-by-recreation** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Gasoline** est une démo pour MS-DOS réalisée par le groupe finlandais
Recreation pour la compétition de démos PC non accélérées de l'Assembly
1999, qu'elle a gagnée. La musique est jouée par MIDAS sur une Gravis
UltraSound ou une Sound Blaster.

Code et scènes 3D : Spector. Musique : Limbo Duck. Graphismes : Los.

**gasoline-by-recreation** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. Après le
chargement de ses scènes, la démo demande la profondeur des couleurs :
le lanceur répond 1 (32 bits par pixel). DOSBox-X se ferme à la fin de
la démo.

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
    **GASOLINE** pour la lancer, puis **1** pour 32 bits par pixel (ou
    une autre profondeur) à la question « Bpp? ».

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/gasoline-by-recreation/GASOLINE.EXE.init*
:   L'exécutable MS-DOS de la démo, avec ses données. Il s'ouvre
    lui-même en lecture-écriture : le lanceur en place une copie
    modifiable, nommée GASOLINE.EXE, dans un dossier de travail propre à
    l'utilisateur, *$XDG_RUNTIME_DIR/gasoline-by-recreation*, supprimé à
    la fermeture de DOSBox-X.

*/usr/share/gasoline-by-recreation/HAIRO3.XM*
:   La musique de la démo.

*/usr/share/gasoline-by-recreation/gasoline-by-recreation.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=1611

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Recreation.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
