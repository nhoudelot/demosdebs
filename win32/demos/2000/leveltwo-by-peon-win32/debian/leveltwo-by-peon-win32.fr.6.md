% leveltwo-by-peon-win32(6) Manuel de Level two
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Peon
% 2026-12-08

# NOM
leveltwo-by-peon-win32 - lanceur de la démo Level two de Peon

# SYNOPSIS
**leveltwo-by-peon-win32** [**\--help** | **\--version**]

# DESCRIPTION
**leveltwo-by-peon-win32** lance *Level two*, une démo Windows de Peon,
classée 8e de la compétition « PC demo » de la Demobit 2000. Sa musique
vient de la comédie musicale Lord of the Dance.

L'exécutable Windows L2FULLSC.EXE, la version plein écran de la démo, est
lancé avec **wine**(1), dans le préfixe Wine *~/.wine*, et dessine en
OpenGL. La démo n'a pas de fenêtre de configuration : elle démarre
directement en plein écran, dans la résolution du bureau.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran, sans gamescope.
    Exemple : `APP_RES=1024x768 leveltwo-by-peon-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo remplit
    tout l'écran, dans sa résolution.

# FICHIERS
*/usr/share/win32/apps/leveltwo-by-peon-win32/*
:   Les fichiers de la démo : L2FULLSC.EXE (plein écran), L2WINDOW.EXE
    (dans une fenêtre) et L2COMPO.EXE (la version de la compétition), qui
    ne sont plus compressés avec UPX, le dossier data, file_id.diz et le
    lien bass.dll vers la bibliothèque BASS 0.8 du paquet bassdll08-win32.

*/etc/leveltwo-by-peon-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
L2WINDOW.EXE et L2COMPO.EXE sont installés mais le lanceur ne les
utilise pas : lancez-les avec **wine**(1) depuis le dossier de la démo.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1113

# AUTEURS
Level two a été réalisée par Peon.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
