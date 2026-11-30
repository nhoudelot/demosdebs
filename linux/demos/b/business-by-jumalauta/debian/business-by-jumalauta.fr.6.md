% business-by-jumalauta(6) Version 1.0 | Manuel utilisateur de Business
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jumalauta
% 2026-11-30

# NOM
**business-by-jumalauta** - Business, démo de Jumalauta

# SYNOPSIS
**business-by-jumalauta** [*options*]

# DESCRIPTION
**Business** est une démo de Jumalauta, sortie en mars 2012. Elle a été classée
1re du concours de démos d'Instanssi 2012.

« Le prédicateur dit que c'est la fin des temps... il dit que les rivières
d'Amérique s'assèchent. Les taux d'intérêt montent, les marchés boursiers
baissent. »

Sans **\--noMenu**, une fenêtre demande d'abord la résolution. Appuyez sur Échap
pour quitter la démo.

# OPTIONS
**\--help**
:   Affiche l'aide du lanceur et quitte. Doit être la première option.

**\--noMenu**
:   Lance la démo sans le menu.

**\--resolution** *largeur*x*hauteur*
:   Taille de l'image, par exemple **1024x768**. La valeur par défaut est
    1280x720.

**\--fullscreen** *0*|*1*
:   Lance la démo dans une fenêtre (0) ou en plein écran (1, par défaut).

**\--muteSound**
:   Ne joue pas la musique.

**\--changePosition** *secondes*
:   Démarre la démo à cette position.

**\--resolution** et **\--fullscreen** ne sont prévues que pour être utilisées
avec **\--noMenu**.

# BOGUES
L'exécutable est celui fourni par l'amont, pour i386. Il ne vérifie pas que la
valeur d'une option est présente, et plante quand elle manque.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=58845>

# AUTEURS
Code de Haluttu maksullinen bisnesnainen, musique de Anteeksi neiti, mutta
antaisitteko powerpointillisen slidejä?

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
