% demosceneactivist-by-nuance-win32(6) Manuel de Demoscene Activist
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nuance
% 2026-12-09

# NOM
demosceneactivist-by-nuance-win32 - lanceur de la démo Demoscene Activist de Nuance

# SYNOPSIS
**demosceneactivist-by-nuance-win32** [**\--help** | **\--version**]

# DESCRIPTION
**demosceneactivist-by-nuance-win32** lance *Demoscene Activist*, une
démo Windows de Nuance, classée 6e dans la compétition de démos PC de la
Breakpoint 2005. C'est l'invitation officielle de la Buenzli 14.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo ouvre d'abord sa fenêtre de
configuration :

**640 x 480**, **800 x 600**, **1024 x 768**
:   Le mode d'écran. Par défaut : 1024 x 768.

**Fullscreen**
:   Lance la démo en plein écran (coché par défaut) ou dans une fenêtre.

**Music**
:   Joue la musique (coché par défaut).

**Go**
:   Lance la démo.

**Leave**
:   Quitte sans lancer la démo.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, le plus grand mode de la fenêtre de configuration.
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
    Exemple : `APP_RES=1024x768 demosceneactivist-by-nuance-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran dans le mode choisi.

# FICHIERS
*/usr/share/win32/apps/demosceneactivist-by-nuance-win32/*
:   Les fichiers de la démo : activist.exe, les DLL de DevIL et le
    dossier Data. fmod.dll est un lien vers la DLL FMOD 3.75 du paquet
    fmoddll375-win32.

*/etc/demosceneactivist-by-nuance-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=16365

# AUTEURS
Demoscene Activist a été réalisée par Nuance : code de pro et naitandu,
musique de malik trey avec svenja, graphismes 3D de cosmic, graphismes 2D
de raven et fireball, synchronisation et design de gendrift.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
