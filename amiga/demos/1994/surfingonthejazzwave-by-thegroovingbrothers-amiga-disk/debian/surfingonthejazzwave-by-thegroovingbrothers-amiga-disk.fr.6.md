% surfingonthejazzwave-by-thegroovingbrothers-amiga-disk(6) Version 1.0+2 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Grooving Brothers
% 2026-12-07

# NOM
surfingonthejazzwave-by-thegroovingbrothers-amiga-disk - lanceur du musicdisk Amiga Surfing on the Jazz Wave de The Grooving Brothers

# SYNOPSIS
**surfingonthejazzwave-by-thegroovingbrothers-amiga-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Surfing on the Jazz Wave** est un musicdisk de jazz sur deux
disquettes pour Amiga, réalisé par The Grooving Brothers (Tone, Chrylian
et Marck).

**surfingonthejazzwave-by-thegroovingbrothers-amiga-disk** lance le
musicdisk avec **fs-uae**(1). La machine émulée est un Amiga 1200 avec
un 68020 et 2 Mio de mémoire fast, démarré avec la ROM libre AROS du
paquet **amiga-kickstartaros** : aucun Kickstart de Commodore n'est
nécessaire. La première disquette est dans DF0: et la seconde dans DF1:,
il n'y a donc pas de changement de disquette. Après un court texte des
auteurs, le musicdisk se décompresse et démarre.

Par défaut, le musicdisk tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance le musicdisk en plein écran. C'est le mode par défaut.

**\--window**
:   Lance le musicdisk dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**F12**
:   Ouvre le menu de fs-uae, qui permet aussi de le quitter.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk.fs-uae*
:   Configuration fs-uae du musicdisk.

*/usr/share/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk1.adz*, *surfingonthejazzwave-by-thegroovingbrothers-amiga-disk2.adz*
:   Images des deux disquettes du musicdisk.

# BOGUES
fs-uae n'est pas fermé à la fin : utilisez le menu de fs-uae (**F12**)
ou fermez la fenêtre.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=12752>

# AUTEURS
Surfing on the Jazz Wave a été réalisé par The Grooving Brothers.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
