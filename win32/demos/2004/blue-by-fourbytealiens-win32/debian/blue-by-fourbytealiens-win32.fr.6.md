% blue-by-fourbytealiens-win32(6) Manuel de B.L.U.E.
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Four Byte Aliens
% 2026-12-09

# NOM
blue-by-fourbytealiens-win32 - lanceur de la démo B.L.U.E. de Four Byte Aliens

# SYNOPSIS
**blue-by-fourbytealiens-win32** [**\--help** | **\--version**]

# DESCRIPTION
**blue-by-fourbytealiens-win32** lance *B.L.U.E.*, une démo Windows de
Four Byte Aliens, classée 1re à la Krangparty act 10 en 2004.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo ouvre d'abord sa fenêtre de
configuration, « 4ba std config » :

**Mode**
:   Le mode d'écran, de 320x200 à 1280x1024, en 16 ou 32 bits.
    Par défaut : 800x600, 32 bits.

**Windowed**
:   Lance la démo dans une fenêtre au lieu du plein écran.

**Quality**
:   High, Normal (par défaut), Poor ou Terrible.

**Go**
:   Lance la démo.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1280x1024, le plus grand mode de la fenêtre de configuration.
Gamescope affiche le mode choisi en plein écran en gardant son ratio
(bandes noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, sans
    gamescope. Choisissez un mode qui ne dépasse pas le bureau virtuel.
    Exemple : `APP_RES=800x600 blue-by-fourbytealiens-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran dans le mode choisi.

# FICHIERS
*/usr/share/win32/apps/blue-by-fourbytealiens-win32/*
:   Les fichiers de la démo : 0x4ba04D.exe et son fichier de données
    0x4ba04D.4ba.

*/etc/blue-by-fourbytealiens-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=12310

# AUTEURS
B.L.U.E. a été réalisée par Four Byte Aliens : freebe, kenho et perpan.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
