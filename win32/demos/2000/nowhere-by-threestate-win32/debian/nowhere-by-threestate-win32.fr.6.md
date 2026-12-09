% nowhere-by-threestate-win32(6) Manuel de nowhere
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Threestate
% 2026-12-08

# NOM
nowhere-by-threestate-win32 - lanceur de la démo nowhere de Threestate

# SYNOPSIS
**nowhere-by-threestate-win32** [**\--help** | **\--version**]

# DESCRIPTION
**nowhere-by-threestate-win32** lance *nowhere* (version corrigée), une
démo Windows de Threestate, classée 2e de la compétition « PC demo » de
la Takeover 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le DirectDraw et le Direct3D de Wine. Une
fenêtre de configuration s'ouvre d'abord : gardez la carte vidéo et la
profondeur de couleurs, cochez « Run the demo in fullscreen », puis
cliquez sur « Going Nowhere » pour lancer la démo (« Going Windows »
quitte).

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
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
    Exemple : `APP_RES=800x600 nowhere-by-threestate-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/nowhere-by-threestate-win32/*
:   Les fichiers de la démo : demo.exe, le moteur Axiom et Zeus
    (Axiom.dll, Zeus.dll), les scènes (\*.srx), nowhere.stv, sound.vic,
    entry.nfo et le lien fmod.dll vers la bibliothèque FMOD 3.20a du
    paquet fmoddll320a-win32.

*/etc/nowhere-by-threestate-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=161

# AUTEURS
nowhere a été réalisée par Threestate : code par Sagacity et Sarix,
design par Stevie.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
