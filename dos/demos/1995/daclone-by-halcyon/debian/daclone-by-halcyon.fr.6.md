% daclone-by-halcyon(6) Da Clone | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Halcyon
% 2026-12-04

# NOM
daclone-by-halcyon - lance la démo MS-DOS Da Clone de Halcyon dans DOSBox-X

# SYNOPSIS
**daclone-by-halcyon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Da Clone** est une démo pour MS-DOS publiée par le groupe finlandais
Halcyon en juin 1995. La musique est jouée par le MIDAS Sound System,
qui gère la Gravis UltraSound et la Sound Blaster.

**daclone-by-halcyon** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse d'un i486DX-40. DOSBox-X se ferme à la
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
    **DA_CLONE** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/daclone-by-halcyon/DA_CLONE.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/daclone-by-halcyon/KUVA.DAT.init*
:   Le fichier de données de la démo. La démo l'ouvre en lecture-écriture :
    le lanceur en place une copie modifiable, nommée KUVA.DAT, dans un
    dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/daclone-by-halcyon*, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/daclone-by-halcyon/daclone-by-halcyon.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/daclone-by-halcyon/JOKU.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=2085

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Halcyon.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
