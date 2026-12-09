% sts04instantzen-by-synesthetics-win32(6) Manuel de STS-04: Instant Zen
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Synesthetics
% 2026-12-09

# NOM
sts04instantzen-by-synesthetics-win32 - lanceur de la démo STS-04: Instant Zen de Synesthetics

# SYNOPSIS
**sts04instantzen-by-synesthetics-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sts04instantzen-by-synesthetics-win32** lance *STS-04: Instant Zen*,
une démo Windows de Synesthetics, classée 2e dans la compétition de
démos (toutes plateformes) de l'Assembly 2005.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo ouvre d'abord sa fenêtre de
configuration, « Synesthetics » :

**Liste des modes**
:   Les modes d'écran fournis par Wine, avec leur profondeur de couleur
    et leur fréquence. Par défaut : 640 x 480, 32 bpp, 60 Hz.

**4:3**, **16:10**, **16:9**
:   Le ratio de l'image à l'écran. Choisissez le ratio de l'écran quand
    le pilote graphique étire le mode choisi sur tout l'écran, et sinon
    le ratio du mode.

**Fullscreen**
:   Lance la démo en plein écran (coché par défaut) ou dans une fenêtre.

**Loop**
:   Joue la démo en boucle.

**Anti-alias**
:   Active l'anticrénelage plein écran (coché par défaut).

**Run**
:   Lance la démo.

**Exit**
:   Quitte sans lancer la démo.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille.
    Choisissez un mode qui ne dépasse pas le bureau virtuel.
    Exemple : `APP_RES=1280x720 sts04instantzen-by-synesthetics-win32`

# FICHIERS
*/usr/share/win32/apps/sts04instantzen-by-synesthetics-win32/*
:   Les fichiers de la démo : sts-04.exe, libjpeg.6.dll et datafile.dat.
    fmod.dll est un lien vers la DLL FMOD 3.75 du paquet
    fmoddll375-win32.

*/etc/sts04instantzen-by-synesthetics-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
L'écran passe dans le mode choisi, et si la démo est tuée, l'écran peut
rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=18359

# AUTEURS
STS-04: Instant Zen a été réalisée par Synesthetics : musique de Man With
No Alias, programmation et visuels de Medicine Man. Elle est diffusée
sous la licence Creative Commons Attribution-NonCommercial-NoDerivs 2.0.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
