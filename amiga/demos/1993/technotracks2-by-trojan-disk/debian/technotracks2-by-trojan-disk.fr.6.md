% technotracks2-by-trojan-disk(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Trojans
% 2026-12-07

# NOM
technotracks2-by-trojan-disk - lanceur de la démo Amiga Techno Tracks 2 de Trojans

# SYNOPSIS
**technotracks2-by-trojan-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Techno Tracks 2** est une démo pour Amiga OCS/ECS sortie par Trojans à
The Gathering 1993.

**technotracks2-by-trojan-disk** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 500+, démarré avec la ROM libre AROS du
paquet **amiga-kickstartaros** : aucun Kickstart de Commodore n'est
nécessaire. La démo démarre depuis l'image de sa disquette, dans le
lecteur DF0:. Elle ne ferme pas fs-uae à la fin : quittez fs-uae par son
menu (**F12**) ou en fermant sa fenêtre.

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
*/usr/share/technotracks2-by-trojan-disk/technotracks2-by-trojan-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/technotracks2-by-trojan-disk/technotracks2-by-trojan-disk.adz*
:   Image de la disquette de la démo (ADF compressé avec gzip).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=16468>

# AUTEURS
Techno Tracks 2 a été réalisée par Trojans.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
