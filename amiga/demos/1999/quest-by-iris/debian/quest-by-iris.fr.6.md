% quest-by-iris(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Illi Recentes ImperatoreS
% 2026-12-07

# NOM
quest-by-iris - lanceur de la démo Amiga Quest d'IRIS

# SYNOPSIS
**quest-by-iris** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Quest** est une démo 3D pour Amiga AGA équipé d'un 68020 et de 16 Mo
de mémoire fast, sortie par le groupe danois Illi Recentes ImperatoreS
(IRIS) à la Mekka & Symposium 1999, où elle a fini 5e de la compétition
de démos Amiga. Code de Hastur et Talpa, graphismes de Ransom et Bandy,
musique de Nutman et Flower, design et scénario de Darkhawk.

**quest-by-iris** lance la démo avec **fs-uae**(1). La machine émulée
est un Amiga 4000/040 avec 32 Mio de mémoire fast Zorro III, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et la
démo est lue sur un second disque dur, en lecture seule (*DH1.zip*). Les
fichiers de la démo sont copiés dans RAM: avant son lancement, car la
démo écrit un fichier temporaire (*Quest.SWP*) dans son dossier. Quand
la démo se termine, fs-uae est fermé.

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
**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/quest-by-iris/quest-by-iris.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/quest-by-iris/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=2888>

# AUTEURS
Quest a été réalisée par Illi Recentes ImperatoreS (IRIS).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
