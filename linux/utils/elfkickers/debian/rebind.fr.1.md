% rebind(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**rebind** - modifie la liaison des symboles globaux d'un fichier objet ELF

## SYNOPSIS

**rebind** [*options*] *fichier* [*symbole* ...]

## DESCRIPTION

**rebind** modifie un fichier objet ELF en changeant la liaison (binding) ou
la visibilité d'un ou plusieurs symboles globaux. **rebind** modifie
directement le fichier objet.

Après le nom du fichier objet viennent les symboles à modifier. Si aucun
symbole n'est donné sur la ligne de commande, leurs noms sont lus sur
l'entrée standard.

## OPTIONS

**-b**, **\-\-binding**=*liaison*
:   Donner aux symboles choisis la liaison *liaison*, qui vaut **global** ou
    **weak**.

**-v**, **\-\-visibility**=*visibilité*
:   Donner aux symboles choisis la visibilité *visibilité*, qui vaut
    **default**, **hidden**, **internal** ou **protected**.

**-w**, **\-\-weaken**
:   Raccourci pour **\-\-binding=weak**.

**-h**, **\-\-hide**
:   Raccourci pour **\-\-visibility=hidden**.

**-i**, **\-\-verbose**
:   Afficher sur la sortie standard les symboles modifiés.

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## VOIR AUSSI

**objcopy**(1), **nm**(1)

## AUTEURS

**rebind** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 2001, 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
