% hospitalsincefriday-by-sanity(6) Version 1.0+7 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sanity
% 2026-12-06

# NOM
hospitalsincefriday-by-sanity - lanceur de l'intro Amiga Hospital Since Friday de Sanity

# SYNOPSIS
**hospitalsincefriday-by-sanity** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Hospital Since Friday** est une intro 40k pour Amiga de Sanity,
classée 15e de la compétition de démos Amiga de The Party 1993, codée
par Tron, avec une musique de Jester.

**hospitalsincefriday-by-sanity** lance l'intro avec **fs-uae**(1). La
machine émulée est un Amiga 1200 (68020) avec 4 Mio de mémoire fast,
démarré avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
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
*/usr/share/hospitalsincefriday-by-sanity/hospitalsincefriday-by-sanity.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/hospitalsincefriday-by-sanity/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=12763>

# AUTEURS
Hospital Since Friday a été réalisée par Sanity.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
