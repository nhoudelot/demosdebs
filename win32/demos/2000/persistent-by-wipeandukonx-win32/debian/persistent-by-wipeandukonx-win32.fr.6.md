% persistent-by-wipeandukonx-win32(6) Manuel de Persistent
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Wipe and Ukonx
% 2026-12-08

# NOM
persistent-by-wipeandukonx-win32 - lanceur de la démo Persistent de Wipe et Ukonx

# SYNOPSIS
**persistent-by-wipeandukonx-win32** [**\--help** | **\--version**]

# DESCRIPTION
**persistent-by-wipeandukonx-win32** lance *Persistent* (version finale),
une démo Windows de Wipe et Ukonx, classée 1re de la compétition « PC
demo » de l'aRTS 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le DirectDraw de Wine. La démo n'a pas de
fenêtre de configuration : elle démarre directement en plein écran en
640x480, avec une image large dans l'écran 4:3. La démo lit sa
résolution dans overground.ini : le paquet Debian la passe de 512
(512x384, qui reste noir avec Wine) à 640.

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
    Exemple : `APP_RES=800x600 persistent-by-wipeandukonx-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/persistent-by-wipeandukonx-win32/*
:   Les fichiers de la démo : persistent.exe, overground.ini (les
    réglages), data.wdt, deem.lwo, Noone3.mo3 et le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32.

*/etc/persistent-by-wipeandukonx-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=476

# AUTEURS
Persistent a été réalisée par Wipe et Ukonx : Belette/Dax, Deemphasis,
Kor/Tsr, Unison/Gol et Yiibee/Kisscool.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
