% entropy-by-medieval-win32(6) Manuel de entropy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Medieval
% 2026-12-08

# NOM
entropy-by-medieval-win32 - lanceur de la démo entropy de Medieval

# SYNOPSIS
**entropy-by-medieval-win32** [**\--help** | **\--version**]

# DESCRIPTION
**entropy-by-medieval-win32** lance *entropy*, une démo Windows de
Medieval, classée 7e de la compétition « PC demo » de The Party 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). La démo a besoin de MFC42.DLL, la bibliothèque
Microsoft Foundation Classes, que Wine ne fournit pas : avant chaque
lancement, le lanceur exécute `winetricks -q mfc42`, qui la télécharge
et l'installe dans le préfixe Wine la première fois (une connexion à
Internet est alors nécessaire), et ne fait plus rien ensuite.

Une fenêtre de configuration s'ouvre d'abord : choisissez « Full
screen », puis cliquez sur « Run! ». La démo dessine en 512x384 en
logiciel (sans accélération 3D).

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
    Exemple : `APP_RES=800x600 entropy-by-medieval-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 512x384.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/entropy-by-medieval-win32/*
:   Les fichiers de la démo : Entropy.exe, fmod.dll (FMOD 3.6), la
    bibliothèque OpenPTC (ptc.dll, hermes.dll), les dossiers Gfx, Models
    et Music et le lien vers le ddraw.dll de d7vk.

*/etc/entropy-by-medieval-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

*~/.wine/drive_c/windows/syswow64/mfc42.dll*
:   La bibliothèque MFC42 installée par **winetricks**(1).

# BOGUES
Sans gamescope, l'écran passe en 512x384, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **winetricks**(1), **gamescope**(1),
https://www.pouet.net/prod.php?which=2389

# AUTEURS
entropy a été réalisée par Medieval : code par Ector, graphismes par
Hexxon, son par Bozo, 3D par Luminous, code supplémentaire par Curly.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
