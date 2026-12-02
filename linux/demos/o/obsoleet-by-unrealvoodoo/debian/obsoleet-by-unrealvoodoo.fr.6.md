% obsoleet-by-unrealvoodoo(6) Manuel utilisateur d'obsoleet
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Unreal Voodoo
% 2026-12-02

# NOM
**obsoleet-by-unrealvoodoo** - la commande qui lance obsoleet, une démo d'Unreal Voodoo

# SYNOPSIS
**obsoleet-by-unrealvoodoo** [**\-\-help**]

# DESCRIPTION
obsoleet est une démo sortie par le groupe finlandais Unreal Voodoo en
août 2004 à l'Assembly, où elle a gagné la compétition de démos. C'est
un hommage aux personnes qui ont fait vivre la demoscene.

Code par hiteck, graphismes et modélisation par ninza et hybrid,
musique par cairbre.

La commande lance le lecteur Linux d'origine (i386, OpenGL, SDL 1.2 via
sdl12-compat) avec la ligne de temps *obsoleet.d3m0*. Le paquet Debian
lance la démo dans une fenêtre de 1024x768, au lieu du plein écran en
640x480.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/obsoleet-by-unrealvoodoo/*
:   Le lecteur (*bin/player*) et les modules du moteur (*modules/*.so*).

*/usr/share/obsoleet-by-unrealvoodoo/obsoleet.d3m0*
:   La ligne de temps de la démo (XML). La taille de la fenêtre, le
    plein écran et la profondeur de couleur sont réglés par le module
    *Screen*, au début du fichier.

*/usr/share/obsoleet-by-unrealvoodoo/data/*
:   Scènes, textures, polices et musique de la démo.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=13033

https://unrealvoodoo.org/prods/obsoleet/

# AUTEURS
obsoleet a été réalisée par Unreal Voodoo.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
