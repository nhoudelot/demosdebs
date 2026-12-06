% globaltrash-by-silents-disk(6) Version 1.0+7 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Silents
% 2026-12-06

# NOM
globaltrash-by-silents-disk - lanceur de la démo Amiga Global Trash de The Silents

# SYNOPSIS
**globaltrash-by-silents-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Global Trash** est une démo pour Amiga OCS/ECS sortie par The Silents
en avril 1991, classée 1re de la compétition de démos Amiga de l'Amiga
Summit Convention 1991. Code de Hannibal.

**globaltrash-by-silents-disk** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 500+, démarré avec la ROM libre AROS du
paquet **amiga-kickstartaros** : aucun Kickstart de Commodore n'est
nécessaire. La démo démarre depuis son image de disquette, insérée dans
le premier lecteur (DF0:), et commence au bout d'environ 20 secondes.

Par défaut, la démo tourne en plein écran. La démo ne ferme pas fs-uae
à la fin : quittez fs-uae depuis son menu (**F12**) ou fermez sa
fenêtre.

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
:   Ouvre le menu de fs-uae, qui permet aussi de quitter fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/globaltrash-by-silents-disk/globaltrash-by-silents-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/globaltrash-by-silents-disk/globaltrash-by-silents-disk.adz*
:   Image de disquette de la démo (ADF compressé avec gzip).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=405>

# AUTEURS
Global Trash a été réalisée par The Silents.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
