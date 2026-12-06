% darkroom-by-stellar(6) Version 1.0+6 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Stellar
% 2026-12-06

# NOM
darkroom-by-stellar - lanceur de l'intro Amiga Darkroom de Stellar

# SYNOPSIS
**darkroom-by-stellar** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Darkroom** est une intro 40k pour Amiga OCS/ECS de Stellar, classée 3e
du concours d'intros 40k Amiga d'Assembly 1994, codée par Dweezil, avec
une musique de Strobo.

**darkroom-by-stellar** lance l'intro avec **fs-uae**(1). La machine
émulée est un Amiga 4000 avec un 68040 et 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**.
L'intro est lue sur un second disque dur, en lecture seule (*DH1.zip*),
et lancée par WHDLoad, avec l'installation faite par StingRay en 2015.
Quand l'intro se termine, fs-uae est fermé.

Par défaut, l'intro tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance l'intro en plein écran. C'est le mode par défaut.

**\--window**
:   Lance l'intro dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**F10**
:   Quitte l'intro (touche de sortie de WHDLoad).

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/darkroom-by-stellar/darkroom-by-stellar.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/darkroom-by-stellar/DH1.zip*
:   Disque dur contenant l'intro et son installation WHDLoad, monté en DH1:.

*~/.local/share/whdload/*
:   Dossier facultatif monté en L: sur l'Amiga émulé.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

*/usr/share/doc/darkroom-by-stellar/ReadMe*
:   ReadMe de l'installation WHDLoad.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3452>

# AUTEURS
Darkroom a été réalisée par Stellar. L'installation WHDLoad a été faite
par StingRay.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
