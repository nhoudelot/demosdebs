% radon-by-thethirdfoundation-win32(6) Manuel de Radon
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Third Foundation and AiR
% 2026-12-09

# NOM
radon-by-thethirdfoundation-win32 - lanceur de la démo Radon de The Third Foundation et AiR

# SYNOPSIS
**radon-by-thethirdfoundation-win32** [**\--help** | **\--version**]

# DESCRIPTION
**radon-by-thethirdfoundation-win32** lance *Radon*, une démo Windows de
The Third Foundation et AiR, classée 2e de la compétition « PC demo » de
l'Ambience 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en Direct3D 7. Une fenêtre de chargement,
« Ambience 2k+1 demo », s'ouvre d'abord, puis la démo tourne en plein
écran en 640x480, sans fenêtre de configuration.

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
    Exemple : `APP_RES=1024x768 radon-by-thethirdfoundation-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/radon-by-thethirdfoundation-win32/*
:   Les fichiers de la démo : radon.exe, les dossiers graphics, models et
    music, et le lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32.

*/etc/radon-by-thethirdfoundation-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Les auteurs expliquent dans file_id.diz que la démo est expérimentale :
pas de synchronisation avec la musique, un seul effet à la fois.

Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=15357

# AUTEURS
Radon a été réalisée par The Third Foundation et AiR : code principal et
système de démo par The Awakener, code par Sabre2th, images par Myst et
Voltath, bande-son par Arathorn.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
