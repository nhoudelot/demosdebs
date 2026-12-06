% gospelkaraoke-by-complex(6) Version 1.0+6 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Complex
% 2026-12-06

# NOM
gospelkaraoke-by-complex - lanceur de la démo Amiga Gospel Karaoke de Complex

# SYNOPSIS
**gospelkaraoke-by-complex** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Gospel Karaoke** est une démo pour Amiga OCS/ECS sortie par le groupe
finlandais Complex en juin 1992, avec une musique de Der HM, un code de
Saviour, un logo de Tomcat, une croix de Cockatrice et des fontes de Jugi.

**gospelkaraoke-by-complex** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré avec la ROM
libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**, et la démo est lue sur
un second disque dur, en lecture seule (*DH1.zip*). Quand la démo se
termine, fs-uae est fermé.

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
**Bouton droit de la souris**
:   Passe en mode karaoké (d'après le texte défilant, qui annonce aussi
    des modes secrets).

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/gospelkaraoke-by-complex/gospelkaraoke-by-complex.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/gospelkaraoke-by-complex/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=5371>

# AUTEURS
Gospel Karaoke a été réalisée par Complex.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
