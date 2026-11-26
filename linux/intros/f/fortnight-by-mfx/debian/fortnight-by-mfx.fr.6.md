% fortnight-by-mfx(6) Version 1.0 | Manuel de Fortnight
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mfx
% 2026-11-25

# NOM
fortnight-by-mfx - intro 64k de mfx, classée 6e à The Party 2001

# SYNOPSIS
**fortnight-by-mfx** [**-w** | *effets*]

# DESCRIPTION
Fortnight est une intro 64k pour Linux sortie par mfx en décembre 2001,
une intro « faite à la va-vite en deux semaines » classée 6e de la
compétition 64k combinée à The Party 2001. Son code source a été publié
avec l'intro.

L'intro démarre en plein écran (640x480), joue toute la production une
fois, puis se termine.

Crédits :

: 216 (code), uncle-x (graphismes, design), nosfe (graphismes, vidéo),
  dixan (musique)

# OPTIONS
**-w**
:   Lance l'intro dans une fenêtre au lieu du plein écran. L'intro démarre
    aussi dans une fenêtre quand le nom de la commande se termine par **w**.

*effets*
:   Option de débogage conservée des sources d'origine : un nombre dont
    les bits choisissent les effets affichés à la place de la séquence
    normale (1, 2, 4…). Elle ne peut pas être combinée avec **-w**.

# TOUCHES
**Échap**, **q**
:   Quitte l'intro.

# ENVIRONNEMENT
**SDL12COMPAT_SYNC_TO_VBLANK**
:   L'intro fixe cette variable à **1** (V-Sync activée) quand elle n'est
    pas déjà définie. Mettez-la à **0** pour désactiver la V-Sync.

# FICHIERS
*/usr/share/fortnight-by-mfx/dxn-sl2.xm*
:   Module musical joué par l'intro (paquet fortnight-by-mfx-data).

# NOTES
Notes d'origine de mfx (*/usr/share/doc/fortnight-by-mfx/infofile*) :

    mfx goes open-source(*):
    'fortnight'
    a 'crap in two weeks' intro

    greets:
    phn, kooma, haujobb, exceed, calodox, retro a.c, damage, farb-rausch,
    byterapers, doomsday, dekadence and all the rest...

Le paquet Debian remplace libmikmod par SDL_mixer, utilise SDL 1.2 via
sdl12-compat, et est construit pour toutes les architectures.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=4788

# AUTEURS
Fortnight a été écrite par mfx : 216, uncle-x, nosfe et dixan.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
