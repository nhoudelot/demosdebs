% lethaldose2-by-faculty-disk(6) Version 1.0+3 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faculty
% 2026-12-07

# NOM
lethaldose2-by-faculty-disk - lanceur de la démo Amiga Lethal Dose 2 de Faculty

# SYNOPSIS
**lethaldose2-by-faculty-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lethal Dose 2** est une démo sur deux disquettes pour Amiga AGA sortie
par Faculty en avril 1994 à The Hammering 1994, où elle a gagné la
compétition de démos Amiga.

**lethaldose2-by-faculty-disk** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 1200 avec un 68020 et 4 Mio de mémoire fast,
démarré avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. La démo démarre depuis l'image
de sa première disquette dans DF0:.

À la fin de la première partie, la démo affiche « Insert Disk and Press
Mouse » : ouvrez le menu de fs-uae (**F12**), mettez la seconde
disquette (*lethaldose2-by-faculty-disk2.adz*) dans DF0:, fermez le menu,
puis appuyez sur le bouton droit de la souris.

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
:   Ouvre le menu de fs-uae, pour changer la disquette de DF0: ou quitter
    fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/lethaldose2-by-faculty-disk/lethaldose2-by-faculty-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/lethaldose2-by-faculty-disk/lethaldose2-by-faculty-disk1.adz*, *lethaldose2-by-faculty-disk2.adz*
:   Images des deux disquettes de la démo.

# BOGUES
La seconde disquette doit être insérée à la main depuis le menu de
fs-uae. fs-uae n'est pas fermé à la fin de la démo : utilisez le menu de
fs-uae ou fermez la fenêtre.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=12348>

# AUTEURS
Lethal Dose 2 a été réalisée par Faculty.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
