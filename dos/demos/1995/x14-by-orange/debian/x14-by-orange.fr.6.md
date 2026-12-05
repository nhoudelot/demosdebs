% x14-by-orange(6) X14 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orange
% 2026-12-04

# NOM
x14-by-orange - lance la démo MS-DOS X14 d'Orange dans DOSBox-X

# SYNOPSIS
**x14-by-orange** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**X14** est une démo pour MS-DOS réalisée par le groupe finlandais
Orange, gagnante de la compétition de démos PC de la Juhla 2 en 1995.
La musique est jouée par ProTracker for GUS.

Code : Hoplite. Musique : Dune. Graphismes : Der Piipo.

**x14-by-orange** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de la démo. Le texte de la démo demande de ne pas
appuyer sur **Échap**.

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
    **X14** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/x14-by-orange/X14.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/x14-by-orange/DATA.DAT.init*, */usr/share/x14-by-orange/X14.S3M.init*
:   Les données et la musique de la démo. La démo les ouvre en
    lecture-écriture : le lanceur en place des copies modifiables,
    nommées DATA.DAT et X14.S3M, dans un dossier de travail propre à
    l'utilisateur, *$XDG_RUNTIME_DIR/x14-by-orange*, supprimé à la
    fermeture de DOSBox-X.

*/usr/share/x14-by-orange/x14-by-orange.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/x14-by-orange/INFOFILE*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=1301

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Orange.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
