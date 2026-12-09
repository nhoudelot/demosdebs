% thisis-by-orion-win32(6) Manuel de This Is
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NOM
thisis-by-orion-win32 - lanceur de la démo This Is d'Orion

# SYNOPSIS
**thisis-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**thisis-by-orion-win32** lance *This Is*, une démo Windows d'Orion,
classée 3e de la compétition « PC demo » de la Takeover 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le DirectDraw et le Direct3D de Wine. Après le
logo d'Orion, une fenêtre de configuration s'ouvre : gardez le pilote et
le périphérique, choisissez la résolution, cochez « Fullscreen », puis
cliquez sur « Start ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors la plus grande résolution proposée.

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
    Exemple : `APP_RES=1024x768 thisis-by-orion-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/thisis-by-orion-win32/*
:   Les fichiers de la démo : ThisIs.exe, qui contient toutes les données,
    et le lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32.

*/etc/thisis-by-orion-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=51

# AUTEURS
This Is a été réalisée par Orion : code par NiaKoOL et JaYLeE, graphismes
par Splif, Danube et Kacy|GLOU, musique par Willbe.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
