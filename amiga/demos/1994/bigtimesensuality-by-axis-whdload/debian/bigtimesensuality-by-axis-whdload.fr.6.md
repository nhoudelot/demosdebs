% bigtimesensuality-by-axis-whdload(6) Version 1.5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Axis
% 2026-12-07

# NOM
bigtimesensuality-by-axis-whdload - lanceur de la démo Amiga Big Time Sensuality d'Axis

# SYNOPSIS
**bigtimesensuality-by-axis-whdload** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Big Time Sensuality** est une démo sur deux disquettes pour Amiga AGA
sortie par Axis en mars 1994. Code d'Anthony, graphismes de Lowlife,
musique de h0l.

**bigtimesensuality-by-axis-whdload** lance la démo avec **fs-uae**(1).
La machine émulée est un Amiga 1200 avec 8 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**. La
démo est lancée par l'installation WHDLoad corrigée par Graham/Oxyron et
StingRay (version 1.5), avec les images des deux disquettes d'origine.
WHDLoad écrit à côté de son slave : le lanceur extrait donc *DH1.zip*
dans */tmp/bigtimesensuality-by-axis-whdload/* et le supprime à la
fermeture de fs-uae. Quand on quitte la démo, fs-uae est fermé.

Par défaut, la démo tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance la démo en plein écran. C'est le mode par défaut.

**\--window**
:   Lance la démo dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**F10**
:   Quitte la démo (QuitKey de WHDLoad), puis fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/bigtimesensuality-by-axis-whdload/bigtimesensuality-by-axis-whdload.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/bigtimesensuality-by-axis-whdload/DH1.zip*
:   Installation WHDLoad et images des disquettes, extraites à chaque
    lancement.

*/tmp/bigtimesensuality-by-axis-whdload/*
:   Disque dur extrait, monté en DH1: pendant la démo.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3449>

# AUTEURS
Big Time Sensuality a été réalisée par Axis. L'installation WHDLoad a été
corrigée par Graham/Oxyron et StingRay.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
