% ringingadoorbell-by-movement(6) Version 1.0+7 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Movement
% 2026-12-06

# NOM
ringingadoorbell-by-movement - lanceur de l'intro Amiga Ringing a Doorbell de Movement

# SYNOPSIS
**ringingadoorbell-by-movement** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Ringing a Doorbell** est une courte intro humoristique pour Amiga
sortie par Movement en octobre 1993, avec des crédits à Heatbeat,
Toastmaster et Milkshake. Elle dure environ une demi-minute.

**ringingadoorbell-by-movement** lance l'intro avec **fs-uae**(1). La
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
*/usr/share/ringingadoorbell-by-movement/ringingadoorbell-by-movement.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/ringingadoorbell-by-movement/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=53254>

# AUTEURS
Ringing a Doorbell a été réalisée par Movement.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
