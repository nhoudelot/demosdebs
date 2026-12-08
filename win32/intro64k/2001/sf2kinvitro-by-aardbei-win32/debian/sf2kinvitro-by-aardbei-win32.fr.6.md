% sf2kinvitro-by-aardbei-win32(6) Manuel de SF2K Invitro
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Aardbei
% 2026-12-08

# NOM
sf2kinvitro-by-aardbei-win32 - lanceur de la démo SF2K Invitro d'Aardbei

# SYNOPSIS
**sf2kinvitro-by-aardbei-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sf2kinvitro-by-aardbei-win32** lance *SF2K Invitro*, la démo Windows
d'invitation à la party sf2k 2001 d'Aardbei, classée 3e de la
compétition « PC demo » de l'Ambience 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 et le Direct3D 9
de Wine (Direct3D sur Vulkan). La musique est jouée par la bibliothèque
FMOD 3.20a fournie avec la démo. La démo tourne dans une fenêtre de
640x480.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope, qui
affiche sa fenêtre en plein écran en gardant son ratio 4:3 (bandes
noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**
:   Avec une taille comme *800x600*, lance la démo dans un bureau
    virtuel Wine de cette taille, sans gamescope.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo tourne
    dans une fenêtre de 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/sf2kinvitro-by-aardbei-win32/*
:   L'exécutable de la démo, sf2k_invitro.exe, son fmod.dll, ses images
    (Gfx), sa musique (Music) et ses objets (Objects), et les liens vers
    les d3d8.dll et d3d9.dll de dxvk.

*/etc/sf2kinvitro-by-aardbei-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
La démo écrit un journal, *Unicorn - LOG.html*, à côté de son
exécutable. Le dossier installé est en lecture seule : aucun journal
n'est écrit, et la démo fonctionne quand même.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1493

# AUTEURS
SF2K Invitro a été réalisée par Aardbei : code par Ile et Rob,
graphismes par Mirage, musique par Screes, synchronisation par Joegi,
commentaires par JAL.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
