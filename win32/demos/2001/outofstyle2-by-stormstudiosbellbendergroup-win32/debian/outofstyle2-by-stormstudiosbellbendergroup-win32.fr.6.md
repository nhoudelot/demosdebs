% outofstyle2-by-stormstudiosbellbendergroup-win32(6) Manuel de Out Of Style 2
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Storm Studios and Hellbender Group
% 2026-12-09

# NOM
outofstyle2-by-stormstudiosbellbendergroup-win32 - lanceur de la démo Out of Style 2 de Storm Studios et Hellbender Group

# SYNOPSIS
**outofstyle2-by-stormstudiosbellbendergroup-win32** [**\--help** | **\--version**]

# DESCRIPTION
**outofstyle2-by-stormstudiosbellbendergroup-win32** lance *Out of
Style 2*, une démo Windows de Storm Studios et Hellbender Group, classée
15e de la compétition « combined demo » de l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. Il dessine en logiciel avec OpenPTC, et la bibliothèque d7vk
remplace le DirectDraw de Wine (DirectDraw sur Vulkan). La démo démarre
directement, en plein écran en 640x480, sans fenêtre de configuration.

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
    Exemple : `APP_RES=1024x768 outofstyle2-by-stormstudiosbellbendergroup-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/outofstyle2-by-stormstudiosbellbendergroup-win32/*
:   Les fichiers de la démo : out.exe, demo.mo3 (la musique), le dossier
    RESOURCE, hermes.dll (HERMES 1.2), le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien vers le
    ddraw.dll de d7vk.

*/etc/outofstyle2-by-stormstudiosbellbendergroup-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3329

# AUTEURS
Out of Style 2 a été réalisée par Storm Studios et Hellbender Group :
code par Geltorn et FatCrazer (aussi au design), modèles 3D par Red,
graphismes 2D par Yuran G, iCE DraGon et NUR 5D, musique par Manwe.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
