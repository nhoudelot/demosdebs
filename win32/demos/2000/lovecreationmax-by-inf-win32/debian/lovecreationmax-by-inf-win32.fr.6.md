% lovecreationmax-by-inf-win32(6) Manuel de love creation MAX
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,inf
% 2026-12-08

# NOM
lovecreationmax-by-inf-win32 - lanceur de la démo love creation MAX d'inf

# SYNOPSIS
**lovecreationmax-by-inf-win32** [**\--help** | **\--version**]

# DESCRIPTION
**lovecreationmax-by-inf-win32** lance *love creation MAX*, une démo
Windows d'inf, classée 1re de la compétition « PC demo » de The Party
2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Une fenêtre de configuration s'ouvre
d'abord : choisissez la résolution, les profondeurs du frame buffer et du
depth buffer et la sortie son, cochez « Fullscreen », puis cliquez sur
« Start ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Cochez alors
« Fullscreen » et « Use Desktop Settings » : la démo garde le mode de
l'écran de gamescope.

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
    Exemple : `APP_RES=1024x768 lovecreationmax-by-inf-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/lovecreationmax-by-inf-win32/*
:   Les fichiers de la démo : love.exe, le dossier data et fmod.dll
    (FMOD 3.6, décompressé d'UPX à la construction du paquet).

*/etc/lovecreationmax-by-inf-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Dans gamescope, si « Use Desktop Settings » n'est pas coché, la démo
change le mode de l'écran et gamescope s'arrête, ce qui termine la démo.

Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1230

# AUTEURS
love creation MAX a été réalisée par inf : code par Krav, graphismes par
Tmk.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
