% sstrip(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**sstrip** - tronque les fichiers ELF pour retirer ce qui ne fait pas partie du programme

## SYNOPSIS

**sstrip** [*options*] *fichier* ...

## DESCRIPTION

**sstrip** retire la fin d'un fichier ELF qui ne contribue pas à l'image
mémoire du programme.

**sstrip** modifie directement le fichier indiqué, au lieu d'écrire le
nouveau contenu ailleurs.

## OPTIONS

**-z**, **\-\-zeroes**, **\-\-zeros**
:   Essayer de retirer aussi les octets nuls à la fin du fichier.

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## NOTES

**sstrip** repère les parties d'un binaire ELF qui sont chargées en mémoire à
l'exécution, puis tronque le fichier pour retirer tout ce qui se trouve
après. En général, cela supprime la table des en-têtes de sections et
diverses autres tables dont le chargeur de programmes n'a pas besoin.

Une bibliothèque partagée traitée ainsi reste utilisable par l'éditeur de
liens dynamique, mais plus par l'éditeur de liens statique.

Retirer les octets nuls de fin peut parfois empêcher un binaire de
fonctionner, selon la structure ELF tronquée. Comme cette option ne fait en
général gagner que quelques octets, elle n'est utile que dans de rares cas.

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## VOIR AUSSI

**strip**(1), **elfls**(1)

## AUTEURS

**sstrip** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 1999, 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
