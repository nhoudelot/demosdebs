% glass-by-psikorp-win32(6) Manuel de glass
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,psikorp
% 2026-12-08

# NOM
glass-by-psikorp-win32 - lanceur de l'intro glass de Psikorp

# SYNOPSIS
**glass-by-psikorp-win32** [**\--help** | **\--version**]

# DESCRIPTION
**glass-by-psikorp-win32** lance *glass*, une intro Windows de 64 Ko de
Psikorp, classée 1re de la compétition « combined 64k intro » de The
Gathering 2000.

L'exécutable Windows utilise OpenGL. Il est lancé avec **wine**(1), dans
le préfixe Wine *~/.wine*, et ses appels OpenGL vont au pilote OpenGL du
système : dxvk et d7vk, qui ne traduisent que Direct3D, ne servent pas.

L'intro ouvre d'abord une fenêtre de configuration : choisissez la
résolution dans la liste (de 160x120 à 1600x1200), cochez ou décochez
**Fullscreen** et **Music**, puis cliquez sur **OK**.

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
    Exemple : `APP_RES=800x600 glass-by-psikorp-win32`. gamescope n'est
    pas utilisé.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    l'intro passe elle-même l'écran dans le mode choisi.

# FICHIERS
*/usr/share/win32/apps/glass-by-psikorp-win32/*
:   L'exécutable de l'intro, glAss.exe.

*/etc/glass-by-psikorp-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, un mode 4:3 est étiré sur toute la largeur d'un écran
large.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=94

# AUTEURS
glass a été réalisée par Psikorp, en Suède.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
