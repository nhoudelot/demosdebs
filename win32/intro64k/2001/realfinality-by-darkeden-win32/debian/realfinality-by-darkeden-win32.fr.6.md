% realfinality-by-darkeden-win32(6) Manuel de Real Finality
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,darkeden studios
% 2026-12-08

# NOM
realfinality-by-darkeden-win32 - lanceur de l'intro real finality de Dark Eden

# SYNOPSIS
**realfinality-by-darkeden-win32** [**\--help** | **\--version**]

# DESCRIPTION
**realfinality-by-darkeden-win32** lance *real finality*, « a benchmark
in 40k » de Dark Eden (darkeden studios), classée 5e de la compétition
« PC 64k intro » de l'Addict Anniversary 2001.

L'exécutable Windows, qui utilise OpenGL, est lancé avec **wine**(1),
dans le préfixe Wine *~/.wine*. L'intro tourne en plein écran, en
640x480.

Quand **gamescope**(1) est installé, l'intro tourne dans gamescope, qui
l'affiche en plein écran en gardant son ratio 4:3 (bandes noires), sans
changer le mode de l'écran.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**
:   Avec une taille comme *800x600*, lance l'intro dans un bureau
    virtuel Wine de cette taille, sans gamescope.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'intro passe
    elle-même l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/realfinality-by-darkeden-win32/*
:   L'exécutable de l'intro, realfin.exe.

*/etc/realfinality-by-darkeden-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
L'écran reste noir vingt à cinquante secondes après le lancement, le
temps que l'intro calcule ses données.

Sans gamescope, le mode 640x480 est étiré sur toute la largeur d'un écran
large.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=71474

# AUTEURS
real finality a été réalisée par Dark Eden (darkeden studios).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
