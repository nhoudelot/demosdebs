% soepkip9-by-kontvlokkenposse-win32(6) Manuel de soepkip 9
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kontvlokken Posse
% 2026-12-08

# NOM
soepkip9-by-kontvlokkenposse-win32 - lanceur de la démo soepkip 9 de Kontvlokken Posse

# SYNOPSIS
**soepkip9-by-kontvlokkenposse-win32** [**\--help** | **\--version**]

# DESCRIPTION
**soepkip9-by-kontvlokkenposse-win32** lance *soepkip 9*, une démo
Windows de Kontvlokken Posse, classée 1re de la compétition « fast demo »
de la Takeover 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). La démo n'a pas de fenêtre de configuration :
elle démarre directement en plein écran.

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
    Exemple : `APP_RES=800x600 soepkip9-by-kontvlokkenposse-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/soepkip9-by-kontvlokkenposse-win32/*
:   Les fichiers de la démo : DISCO.EXE, KONTVLOK.PAK, les images
    (\*.IMV), DATA.MP3, le lien BASS.DLL vers la bibliothèque BASS 0.7 du
    paquet bassdll07-win32 et le lien vers le ddraw.dll de d7vk.

*/etc/soepkip9-by-kontvlokkenposse-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=26403

# AUTEURS
soepkip 9 a été réalisée par Kontvlokken Posse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
