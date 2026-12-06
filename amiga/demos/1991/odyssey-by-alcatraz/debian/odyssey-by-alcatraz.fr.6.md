% odyssey-by-alcatraz(6) Version 1.1+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alcatraz
% 2026-12-06

# NOM
odyssey-by-alcatraz - lanceur de la démo Amiga Odyssey d'Alcatraz

# SYNOPSIS
**odyssey-by-alcatraz** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Odyssey** est une démo de cinq disquettes pour Amiga OCS/ECS sortie par
Alcatraz en décembre 1991, classée 1re de la compétition de démos Amiga
de The Party 1991. Code de Hornet, graphismes de PGCS, musique de Greg,
bruitages de Zoltar.

**odyssey-by-alcatraz** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 4000/040 avec 4 Mio de mémoire fast, démarré avec la
ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**. WHDLoad charge les cinq
disquettes originales de la démo, extraites dans
*/tmp/odyssey-by-alcatraz/* avant le lancement et supprimées ensuite :
aucun changement de disquette n'est nécessaire. Quand la démo se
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
**F10**
:   Quitte la démo (touche de sortie de WHDLoad) et fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/odyssey-by-alcatraz/odyssey-by-alcatraz.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/odyssey-by-alcatraz/DH1.zip*
:   Installation WHDLoad de la démo, extraite dans
    */tmp/odyssey-by-alcatraz/* et montée en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=398>

# AUTEURS
Odyssey a été réalisée par Alcatraz. L'installation WHDLoad a été faite
par Wepl.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
