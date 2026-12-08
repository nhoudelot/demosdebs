% pleasethecookiething-by-aardbei-win32(6) Manuel de please the cookie thing
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,aardbei
% 2026-12-08

# NOM
pleasethecookiething-by-aardbei-win32 - lanceur de l'intro please the cookie thing d'Aardbei

# SYNOPSIS
**pleasethecookiething-by-aardbei-win32** [**\--help** | **\--version**]

# DESCRIPTION
**pleasethecookiething-by-aardbei-win32** lance *please the cookie
thing*, une intro Windows de 64 Ko d'Aardbei, classée 1re de la
compétition « PC 64k intro » de l'Ambience 2000.

L'exécutable Windows utilise OpenGL. Il est lancé avec **wine**(1), dans
le préfixe Wine *~/.wine*, et ses appels OpenGL vont au pilote OpenGL du
système : dxvk et d7vk, qui ne traduisent que Direct3D, ne servent pas.

L'intro ouvre d'abord une fenêtre de configuration : choisissez les
profondeurs de couleur de l'écran et des textures (16 ou 32 bits), la
résolution (de 640x480 à 1600x1200), **Run windowed** (fenêtre) et
**Save/Load textures**, puis cliquez sur **OK**.

Quand **gamescope**(1) est installé, l'intro tourne dans gamescope, qui
affiche le mode choisi en plein écran en gardant son ratio (bandes
noires), sans changer le mode de l'écran.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'intro dans un bureau virtuel Wine de cette taille.
    Exemple : `APP_RES=800x600 pleasethecookiething-by-aardbei-win32`.
    gamescope n'est pas utilisé.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    l'intro passe elle-même l'écran dans le mode choisi.

# FICHIERS
*/usr/share/win32/apps/pleasethecookiething-by-aardbei-win32/*
:   L'exécutable de l'intro, PTCT.exe.

*/etc/pleasethecookiething-by-aardbei-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Dans gamescope, un fin liseré blanc peut apparaître autour de l'image.

Sans gamescope, un mode 4:3 est étiré sur toute la largeur d'un écran
large.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=232

Une restauration de l'intro en JavaScript/WebGL, reconstruite à partir de
l'exécutable : https://jasper2-0.github.io/ptct-webgl/

# AUTEURS
please the cookie thing a été réalisée par Aardbei : textures par oyise,
modélisation 3D par inopia, code système et effets par snq, effets par
ile et rob, musique par crystal score, lecteur de musique par balance.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
