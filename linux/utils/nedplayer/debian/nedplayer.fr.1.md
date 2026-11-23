% nedplayer(1) Version 3.14.98 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NOM

nedplayer - lecteur de productions écrites dans le langage de script NED

# SYNOPSIS

**nedplayer** [*FICHIER*]

# DESCRIPTION

**nedplayer** est le moteur d'exécution du framework Dead Deer de
bartoshe. Il exécute les productions écrites dans le langage de script
NED : productions de la demoscene, présentations interactives et jeux
simples. Il affiche avec OpenGL, joue le son avec OpenAL et Ogg Vorbis, et
lit les images JPEG 2000 et les polices TrueType.

Avec un argument *FICHIER*, **nedplayer** ouvre ce script NED dans une
fenêtre. Les polices sont alors prises dans */usr/share/nedplayer/fonts*.

Sans argument, **nedplayer** lit *data/player.conf* dans le répertoire
courant. C'est ainsi que démarrent les productions empaquetées : leur
lanceur se place dans le répertoire de la production, puis lance
**nedplayer**.

La fenêtre fait 85 % de la hauteur de l'écran, au format 15:9.

# OPTIONS

**nedplayer** n'a pas d'option.

*FICHIER*
: Script NED à exécuter (en général un fichier *.ned*). Un nom relatif
  est résolu par rapport au répertoire courant. Le script s'exécute dans
  une fenêtre.

# CONFIGURATION

*data/player.conf* est un fichier texte de trois lignes :

1. le script NED à exécuter, relatif au répertoire de base de la ligne 2
   (ou un chemin absolu) ;
2. le répertoire de base, en général **.** (le répertoire courant) ; les
   polices sont lues dans son sous-répertoire *fonts/* ;
3. le mode d'affichage : **windowed** ouvre une fenêtre, toute autre
   valeur (**fullscreen** par exemple) passe en plein écran.

Les lignes suivantes sont ignorées. Exemple :

```
data/script_fire_tutorial.ned
.
fullscreen
```

# FICHIERS

*data/player.conf*
: Configuration lue quand **nedplayer** est lancé sans argument.

*/usr/share/nedplayer/fonts/*
: Polices TrueType utilisées par les scripts. Ce sont des liens vers les
  polices du système : *tahoma.ttf* (paquet fonts-wine), *segoe.ttf*
  (paquet fonts-segoe) et les polices Microsoft *arial.ttf*, *cour.ttf*,
  *impact.ttf*, *trebuc.ttf* et *verdana.ttf* (paquet
  ttf-mscorefonts-installer).

# CODE DE RETOUR

**0**
: Fin normale.

**valeur non nulle**
: *FICHIER* ou *data/player.conf* n'a pas pu être ouvert, ou le lecteur
  n'a pas pu démarrer.

# BOGUES

Sur amd64, les scripts sont compilés en code machine x86-64 à
l'exécution. Ce compilateur n'existe pas pour les autres architectures :
le paquet Debian y utilise l'interpréteur de bytecode du moteur, plus
lent.

Un script qui utilise une des polices Microsoft a besoin du paquet
ttf-mscorefonts-installer, qui les télécharge.

# VOIR AUSSI

**nedscript-fire-tutorial**, le tutoriel d'effet de feu (paquet
nedscript-fire-tutorial).

Projet Dead Deer : <https://deaddeer.free.fr/> et
<https://sourceforge.net/projects/deaddeer/>

# AUTEURS

NED Player et le framework Dead Deer sont écrits par Laurent Cancé
Francis (bartoshe).

Empaqueté pour Debian/Ubuntu par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

NED Player is distributed under the GNU General Public License, version 3
or later.
