% dynablasterrevenge-client(6) Version 1.0.2 | Manuel utilisateur de Dynablaster Revenge
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Matthias Varnholt
% 2026-11-28

# NOM
**dynablasterrevenge-client** - remake en 3D du jeu Dynablaster

# SYNOPSIS
**dynablasterrevenge-client**

# DESCRIPTION
**Dynablaster Revenge** est un remake de *Dynablaster* (*Bomberman*), sorti
par Hudson Soft en 1991. Il garde le jeu d'origine et ajoute le multijoueur en
réseau et un rendu 3D en temps réel avec OpenGL. Faites sauter tous les autres
joueurs : ramassez les flammes pour agrandir la portée des bombes et les
bombes pour en poser davantage, et éliminez vos ennemis par des réactions en
chaîne.

Le client peut héberger lui-même une partie, avec des joueurs contrôlés par
l'ordinateur, ou rejoindre un serveur de jeu sur le réseau, comme un
**dynablasterrevenge-server**(6) dédié. Le clavier et les manettes SDL sont
pris en charge.

# OPTIONS
Le programme n'a pas d'options.

# FICHIERS
*$XDG_CONFIG_HOME/dynablasterrevenge/client/game.ini*
:   les réglages du client (par défaut
    *~/.config/dynablasterrevenge/client/game.ini*).

*/usr/share/games/dynablasterrevenge/*
:   les données du jeu (modèles, textures, sons, musiques, niveaux).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dynablasterrevenge-server**(6)

Page du projet : <https://github.com/varnholt/dynablaster_revenge>

# AUTEURS
Dynablaster Revenge a été écrit par Matthias Varnholt et l'équipe de
Dynablaster Revenge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
