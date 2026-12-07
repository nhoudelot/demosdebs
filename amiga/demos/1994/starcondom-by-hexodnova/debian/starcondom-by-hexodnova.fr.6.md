% starcondom-by-hexodnova(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hexod & Nova
% 2026-12-07

# NOM
starcondom-by-hexodnova - lanceur de la démo Amiga Star Condom de Hexod et Nova

# SYNOPSIS
**starcondom-by-hexodnova** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Star Condom** est une démo pour Amiga OCS/ECS, écrite en AMOS, sortie
par Hexod et Nova en avril 1994 à la Saturne Party 2, où elle s'est
classée 9e de la compétition de démos Amiga.

**starcondom-by-hexodnova** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 4000/040 avec 8 Mio de mémoire fast, démarré avec la
ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est un disque dur en
lecture seule (*DH0.zip*) fait des fichiers de la disquette d'origine :
sa séquence de démarrage lance l'intro (StarCondomIntro), puis la démo
(STARCONDOM).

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
:   Ouvre le menu de fs-uae, qui permet aussi de le quitter.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/starcondom-by-hexodnova/starcondom-by-hexodnova.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/starcondom-by-hexodnova/DH0.zip*
:   Disque dur de démarrage contenant la démo, monté en DH0:.

# BOGUES
fs-uae n'est pas fermé à la fin de la démo : le disque de démarrage est
celui d'origine et n'a pas de commande pour quitter l'émulateur. Utilisez
le menu de fs-uae (**F12**) ou fermez la fenêtre.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=92567>

# AUTEURS
Star Condom a été réalisée par Hexod et Nova.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
