% further-by-moppiproductions-win32(6) Manuel de further
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-08

# NOM
further-by-moppiproductions-win32 - lanceur de la démo further de Moppi Productions

# SYNOPSIS
**further-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**further-by-moppiproductions-win32** lance *further*, une démo Windows
de Moppi Productions, présentée dans la compétition « combined demo » de
l'Assembly 2000 (non classée). La démo est jouée par Demopaja, le système
de démo de Moppi.

L'exécutable Windows demopaja.exe est lancé avec **wine**(1), dans le
préfixe Wine *~/.wine*, et dessine en OpenGL. Demopaja a besoin de
MFC42.DLL, la bibliothèque Microsoft Foundation Classes, que Wine ne
fournit pas : avant chaque lancement, le lanceur exécute
`winetricks -q mfc42`, qui la télécharge et l'installe dans le préfixe
Wine la première fois (une connexion à Internet est alors nécessaire), et
ne fait plus rien ensuite.

La fenêtre de Demopaja s'ouvre d'abord : cliquez sur « Show Demo » pour
lancer la démo (« Close » quitte).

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
    Exemple : `APP_RES=800x600 further-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/further-by-moppiproductions-win32/*
:   Les fichiers de la démo : demopaja.exe, further.dmo, 56kb_m.mp3,
    MSVCP60.DLL, les plugins de Demopaja, le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien ijl11.dll
    vers l'Intel JPEG Library 1.1.2 du paquet ijldll112-win32.

*/etc/further-by-moppiproductions-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

*~/.wine/drive_c/windows/syswow64/mfc42.dll*
:   La bibliothèque MFC42 installée par **winetricks**(1).

# BOGUES
Dans un écran plus grand que 640x480 (par exemple 1024x768 dans
gamescope), l'image de la démo est mal placée.

Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **winetricks**(1), **gamescope**(1),
https://www.pouet.net/prod.php?which=157

# AUTEURS
further a été réalisée par Moppi Productions : code et design par Memon,
musique par Sumo Lounge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
