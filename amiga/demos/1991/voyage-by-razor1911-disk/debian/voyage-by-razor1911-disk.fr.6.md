% voyage-by-razor1911-disk(6) Version 1.0+6 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Razor 1911
% 2026-12-06

# NOM
voyage-by-razor1911-disk - lanceur de la démo Amiga Voyage de Razor 1911

# SYNOPSIS
**voyage-by-razor1911-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Voyage** est une démo pour Amiga OCS/ECS sortie par Razor 1911 en
décembre 1991, classée 3e de la compétition de démos Amiga de The Party
1991.

**voyage-by-razor1911-disk** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 500, démarré avec la ROM libre AROS du paquet
**amiga-kickstartaros** : aucun Kickstart de Commodore n'est nécessaire.
La démo démarre depuis son image de disquette, insérée dans le premier
lecteur (DF0:), et commence au bout d'environ 20 secondes.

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
*/usr/share/voyage-by-razor1911-disk/voyage-by-razor1911-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/voyage-by-razor1911-disk/voyage-by-razor1911-disk.adz*
:   Image de disquette de la démo (ADF compressé avec gzip).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3521>

# AUTEURS
Voyage a été réalisée par Razor 1911.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
