% enhaluaisiolla-by-damage-win32(6) Manuel de En haluaisi olla
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damage
% 2026-12-08

# NOM
enhaluaisiolla-by-damage-win32 - lanceur de la démo En haluaisi olla de Damage

# SYNOPSIS
**enhaluaisiolla-by-damage-win32** [**\--help** | **\--version**]

# DESCRIPTION
**enhaluaisiolla-by-damage-win32** lance *En haluaisi olla*, une démo
Windows de Damage, classée 6e de la compétition « combined demo » de
l'Assembly 2000.

L'exécutable Windows DEMO.EXE est lancé avec **wine**(1), dans le préfixe
Wine *~/.wine*, et dessine en OpenGL. La démo n'a pas de fenêtre de
configuration : elle démarre directement en plein écran.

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
    Exemple : `APP_RES=800x600 enhaluaisiolla-by-damage-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/enhaluaisiolla-by-damage-win32/*
:   Les fichiers de la démo : DEMO.EXE, NOSOUND.EXE (la même démo sans
    son, que le lanceur n'utilise pas), le dossier D, LAHJA.MP3, INFO.TXT
    et le lien BASS.DLL vers la bibliothèque BASS 0.8 du paquet
    bassdll08-win32.

*/etc/enhaluaisiolla-by-damage-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=588

# AUTEURS
En haluaisi olla a été réalisée par Damage : code par Ther, graphismes
par Tempest, Smirk et Teppo-.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
