% viewflif(1) Version 0.4 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jon Sneyers
% 2026-11-22

## NOM

**viewflif** - visionneuse simple d'images et d'animations FLIF

## SYNOPSIS

**viewflif** *image.flif*

## DESCRIPTION

**viewflif** affiche une image ou une animation FLIF (Free Lossless Image
Format) dans une fenêtre SDL2. L'image est décodée progressivement dans un
thread séparé : un aperçu de faible qualité apparaît d'abord, puis il
s'affine au fil du décodage. La fenêtre prend ensuite la taille de
l'image, ou est agrandie au maximum si l'image dépasse 80 % de
l'écran dans les deux dimensions. Les animations sont jouées en boucle.

**viewflif** sert surtout à démontrer l'API de décodage progressif de
*libflif0* ; ce n'est pas une visionneuse pratique : elle accepte un seul
nom de fichier, sans zoom ni navigation.

## OPTIONS

**viewflif** n'a aucune option. Si elle ne reçoit pas exactement un
argument, elle affiche un message d'utilisation et quitte.

## TOUCHES

**q**
:   Quitter. Fermer la fenêtre fait aussi quitter le programme.

## VOIR AUSSI

**flif**(1)

<https://flif.info/>

## AUTEURS

**viewflif** a été écrit par Jon Sneyers.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2015 Jon Sneyers.

**viewflif** is released under the Creative Commons CC0 1.0 Universal
license (public domain dedication).
