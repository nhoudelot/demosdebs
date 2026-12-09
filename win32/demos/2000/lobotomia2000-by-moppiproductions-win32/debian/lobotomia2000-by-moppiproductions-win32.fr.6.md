% lobotomia2000-by-moppiproductions-win32(6) Manuel de Lobotomia 2000
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-08

# NOM
lobotomia2000-by-moppiproductions-win32 - lanceur de l'invitation Lobotomia 2000 de Moppi Productions

# SYNOPSIS
**lobotomia2000-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**lobotomia2000-by-moppiproductions-win32** lance *Lobotomia 2000*,
l'invitation pour la party Lobotomia 2000, une démo Windows de Moppi
Productions sortie en août 2000. Elle est jouée par Demopaja, le système
de démo de Moppi.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. L'invitation n'a pas de fenêtre de
configuration : elle démarre directement en plein écran, après quelques
secondes de chargement.

Quand **gamescope**(1) est installé, l'invitation tourne dans gamescope
avec un écran de 640x480, que gamescope affiche en plein écran en gardant
le ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, l'invitation est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'invitation, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'invitation dans un bureau virtuel Wine de cette taille, au
    lieu du plein écran, sans gamescope.
    Exemple : `APP_RES=800x600 lobotomia2000-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'invitation
    change elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/lobotomia2000-by-moppiproductions-win32/*
:   Les fichiers de l'invitation : intro.exe, intro.dmo, l_fin.mp3, les
    plugins de Demopaja (décompressés d'UPX à la construction du paquet),
    le lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien ijl11.dll vers l'Intel JPEG Library 1.1.2
    du paquet ijldll112-win32.

*/etc/lobotomia2000-by-moppiproductions-win32.conf*
:   Nom, description et exécutable de l'invitation, lus par le lanceur.

# BOGUES
Sans gamescope, l'invitation change le mode de l'écran, et si elle est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=728

# AUTEURS
Lobotomia 2000 a été réalisée par Moppi Productions : code et graphismes
par Memon, musique par Sumo Lounge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
