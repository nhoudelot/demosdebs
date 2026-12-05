% planetgroove-by-fudge(6) Planet Groove | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fudge
% 2026-12-04

# NOM
planetgroove-by-fudge - lance la démo MS-DOS Planet Groove de Fudge dans DOSBox-X

# SYNOPSIS
**planetgroove-by-fudge** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Planet Groove** est une démo pour MS-DOS réalisée par le groupe Fudge
pour la compétition de démos PC de The Party 1995, où elle a fini 20e.
La musique est jouée par MikMod et demande une Gravis UltraSound.

Code : Echo. Graphismes : Solon, Seth. Musique : MC.

**planetgroove-by-fudge** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de la démo.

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
    **GROOVE** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/planetgroove-by-fudge/GROOVE.EXE.init*
:   L'exécutable MS-DOS de la démo, avec ses données. Il s'ouvre
    lui-même en lecture-écriture : le lanceur en place une copie
    modifiable, nommée GROOVE.EXE, dans un dossier de travail propre à
    l'utilisateur, *$XDG_RUNTIME_DIR/planetgroove-by-fudge*, supprimé à
    la fermeture de DOSBox-X.

*/usr/share/planetgroove-by-fudge/planetgroove-by-fudge.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=918

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Fudge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
