% s-by-skarla(6) Version 1.0+6 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Skarla
% 2026-12-06

# NOM
s-by-skarla - lanceur de l'intro Amiga S de Skarla

# SYNOPSIS
**s-by-skarla** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**S** est une intro 40k pour Amiga AGA de Skarla, classée 17e du concours
d'intros 40k Amiga de The Party 1994, codée par Jamie et Scarface, avec
des graphismes de Norm, une musique de Marvin et des objets de Horus.

**s-by-skarla** lance l'intro avec **fs-uae**(1). La machine émulée est
un Amiga 1200 avec 4 Mio de mémoire fast, démarré avec la ROM libre AROS
du paquet **amiga-kickstartaros** : aucun Kickstart de Commodore n'est
nécessaire. Le disque de démarrage est l'image de disque dur WHDLoad du
paquet **amiga-whdloadharddisk**. L'intro est lue sur un second disque
dur, en lecture seule (*DH1.zip*), et lancée par WHDLoad, avec
l'installation faite par Psygore en 2011. Quand l'intro se termine,
fs-uae est fermé.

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
*/usr/share/s-by-skarla/s-by-skarla.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/s-by-skarla/DH1.zip*
:   Disque dur contenant l'intro et son installation WHDLoad, monté en DH1:.

*~/.local/share/whdload/*
:   Dossier facultatif monté en L: sur l'Amiga émulé.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

*/usr/share/doc/s-by-skarla/ReadMe*
:   ReadMe de l'installation WHDLoad.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=7852>

# AUTEURS
S a été réalisée par Skarla. L'installation WHDLoad a été faite par
Psygore.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
