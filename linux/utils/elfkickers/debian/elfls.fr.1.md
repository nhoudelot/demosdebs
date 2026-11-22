% elfls(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**elfls** - affiche le contenu d'un fichier ELF

## SYNOPSIS

**elfls** [*options*] *fichier* ...

## DESCRIPTION

**elfls** examine un fichier ELF, lit la table des en-têtes de programme et
la table des en-têtes de sections, puis affiche un résumé du contenu.

## OPTIONS

**-c**, **\-\-sources**
:   Afficher aussi la liste des fichiers sources.

**-d**, **\-\-dependencies**
:   Afficher aussi la liste des dépendances du programme.

**-i**, **\-\-nostr**
:   Ne pas traiter à part les petites entrées. Par défaut, les entrées des
    tables d'en-têtes dont le contenu est surtout ou entièrement une courte
    chaîne terminée par un octet nul (interpréteur, commentaire et notes)
    sont affichées sous la forme de cette chaîne. Avec cette option, elles
    sont affichées comme les autres entrées.

**-p**, **\-\-nopos**
:   Ne pas afficher la position des entrées dans le fichier.

**-P**, **\-\-nophdr**
:   Ne pas afficher la table des en-têtes de programme.

**-S**, **\-\-noshdr**
:   Ne pas afficher la table des en-têtes de sections.

**-w**, **\-\-width**=*N*
:   Limiter la largeur des lignes affichées à *N* caractères. Avec *N* égal
    à zéro, chaque entrée est affichée sur sa propre ligne, sans largeur
    maximale.

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## SORTIE DU PROGRAMME

Pour chaque fichier ELF de la ligne de commande, la sortie comprend, dans
cet ordre : le nom du fichier, les dépendances, les fichiers sources, la
table des en-têtes de programme et la table des en-têtes de sections.

La première ligne donne le nom du fichier et l'architecture pour laquelle
il a été créé. Le nom est suivi d'un astérisque **\*** pour un exécutable,
d'une esperluette **&** pour une bibliothèque partagée, ou d'un dollar **$**
pour un fichier core. Sinon, c'est un fichier objet. C'est la seule ligne
toujours affichée : les autres informations n'apparaissent pas si elles
sont sans objet, absentes du fichier ou masquées par une option.

Viennent ensuite la liste des bibliothèques partagées avec lesquelles le
fichier est lié dynamiquement, puis la liste des fichiers sources utilisés
pour le construire, si cette information est disponible.

## TABLE DES EN-TÊTES DE PROGRAMME

Chaque entrée est affichée sous la forme :

    ind T rwx    pos  size address

*ind*
:   Le numéro de l'entrée dans la table.

*T*
:   Une lettre qui indique le type de l'entrée : **B** données binaires
    (instructions et données du programme), **P** la table des en-têtes de
    programme, **D** les informations d'édition de liens dynamique, **I**
    l'interpréteur (en général le chemin de l'éditeur de liens dynamique),
    **N** une section de notes, **U** les données de déroulement de la pile
    pour les exceptions.

*rwx*
:   Les droits de la mémoire où le contenu est chargé : **r** lecture,
    **w** écriture, **x** exécution. Un **s** en dernière position indique
    que l'entrée contient le point d'entrée du programme.

*pos*
:   La position du contenu dans le fichier, en hexadécimal.

*size*
:   La taille du contenu, en hexadécimal.

*address*
:   L'adresse mémoire où le contenu est chargé, en hexadécimal.

Un nombre hexadécimal précédé de **+** en fin d'entrée indique de combien
l'entrée est plus grande en mémoire que dans le fichier (les octets
supplémentaires sont initialisés à zéro).

## TABLE DES EN-TÊTES DE SECTIONS

Chaque entrée est affichée sous la forme :

    ind T rwx    pos  size name

*ind*
:   Le numéro de l'entrée dans la table.

*T*
:   Une lettre qui indique le type de l'entrée : **B** données du programme,
    **0** données initialisées à zéro (absentes du fichier), **S** table des
    symboles, **$** table de chaînes, **H** table de hachage des symboles
    pour l'édition de liens dynamique, **D** informations d'édition de liens
    dynamique, **P** table de liaison des procédures (PLT), **O** table des
    décalages globaux (GOT), **I** interpréteur, **R** relocations, **V**
    dépendances de versions, **G** informations de débogage, **U** en-tête
    des données de déroulement de la pile, **N** notes, **C** commentaire
    (en général ajouté par le programme qui a créé le fichier).

*rwx*
:   L'utilisation de la mémoire : **r** chargé en mémoire à l'exécution,
    **w** modifiable à l'exécution, **x** instructions exécutables.

*pos*
:   La position du contenu dans le fichier, en hexadécimal.

*size*
:   La taille du contenu, en hexadécimal.

*name*
:   Le nom de la section. Pour une section de relocations, il est suivi de
    deux-points et du numéro de la section concernée. Les sections qui font
    référence à une table de chaînes ou de symboles sont suivies du numéro
    de cette table entre crochets. Un **S** entre crochets après une table
    de chaînes indique la table qui contient les noms des sections.

Sauf avec **\-\-nostr**, les entrées d'interpréteur, de commentaire et de
notes sont simplement affichées sous la forme de la chaîne qu'elles
contiennent.

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## VOIR AUSSI

**objdump**(1), **readelf**(1), **sstrip**(1)

## AUTEURS

**elfls** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 1999, 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
