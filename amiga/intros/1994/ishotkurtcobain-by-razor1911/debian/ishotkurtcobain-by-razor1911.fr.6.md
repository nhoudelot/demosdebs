% ishotkurtcobain-by-razor1911(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Razor 1911
% 2026-12-06

# NOM
ishotkurtcobain-by-razor1911 - lanceur de l'intro Amiga I Shot Kurt Cobain de Razor 1911

# SYNOPSIS
**ishotkurtcobain-by-razor1911** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**I Shot Kurt Cobain** est une intro 40k pour Amiga AGA de Razor 1911,
classée 19e du concours d'intros 40k Amiga de The Party 1994.

**ishotkurtcobain-by-razor1911** lance l'intro avec **fs-uae**(1). La
machine émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et
l'intro est lue sur un second disque dur, en lecture seule (*DH1.zip*).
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
**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/ishotkurtcobain-by-razor1911/ishotkurtcobain-by-razor1911.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/ishotkurtcobain-by-razor1911/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=57961>

# AUTEURS
I Shot Kurt Cobain a été réalisée par Razor 1911.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
