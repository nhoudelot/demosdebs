% lola-by-freshprince(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fresh Prince
% 2026-12-06

# NOM
lola-by-freshprince - lanceur de l'intro Amiga Lola (McIntro) de Fresh Prince

# SYNOPSIS
**lola-by-freshprince** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lola (McIntro)** est une intro 40k pour Amiga AGA de Fresh Prince,
classée 2e du concours d'intros 40k Amiga de The Party 1994, avec une
musique de Slide de Polka Brothers et un replayer de Kata de Balance.

**lola-by-freshprince** lance l'intro avec **fs-uae**(1). La machine
émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré avec la ROM
libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**, et l'intro est lue sur
un second disque dur, en lecture seule (*DH1.zip*). Quand l'intro se
termine, fs-uae est fermé.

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
*/usr/share/lola-by-freshprince/lola-by-freshprince.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/lola-by-freshprince/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=9267>

# AUTEURS
Lola (McIntro) a été réalisée par Fresh Prince.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
