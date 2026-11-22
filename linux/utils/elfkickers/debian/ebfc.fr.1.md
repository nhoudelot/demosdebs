% ebfc(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**ebfc** - compilateur Brainfuck vers ELF

## SYNOPSIS

**ebfc** [*options*] *fichier-source*

## DESCRIPTION

**ebfc** est un compilateur pour le langage de programmation Brainfuck. Il
crée des fichiers ELF 64 bits pour l'architecture Intel x86-64, quelle que
soit l'architecture sur laquelle il tourne.

**ebfc** peut créer des exécutables autonomes, des bibliothèques partagées ou
des fichiers objets. Un fichier objet peut lui-même être destiné à un
exécutable autonome, à une bibliothèque partagée ou à un module d'un
programme plus grand.

## OPTIONS DE TYPE DE SORTIE

Ces options choisissent le type de fichier créé. On suppose ici que le
fichier source s'appelle **foo.b**.

**-x**
:   Compiler le code source en un exécutable autonome nommé **foo**.

**-l**
:   Compiler le code source en une bibliothèque partagée nommée
    **libfoo.so**. Le programme est exporté sous la forme d'une fonction
    nommée **foo()**.

**-c**
:   Compiler le code source en une fonction **foo()**, dans un fichier objet
    **foo.o** destiné à un module d'un exécutable.

**-xc**
:   Compiler le code source en un fichier objet **foo.o**, qui peut ensuite
    être lié en un exécutable autonome.

**-lc**
:   Compiler le code source en une fonction **foo()**, dans un fichier objet
    **foo.o** qui peut ensuite être lié en une bibliothèque partagée.

Si *fichier-source* n'a pas de suffixe **.b** ou **.bf**, le nom complet du
fichier sert à nommer le fichier produit et la fonction. Avec **-x**, le
fichier produit s'appelle alors **a.out**.

## AUTRES OPTIONS

**-a**, **\-\-arg**
:   Compiler la fonction pour qu'elle prenne un argument : un pointeur vers
    le tableau d'octets. Par défaut, **ebfc** compile une fonction sans
    argument, qui utilise un tableau interne. Avec cette option, les objets
    créés par **-c** et **-lc** sont identiques. Cette option ne s'applique
    pas à un exécutable autonome.

**-f**, **\-\-function**=*fonction*
:   Nom de la fonction qui contient le programme compilé. Par défaut, il est
    tiré du nom du fichier source, comme décrit plus haut.

**-i**, **\-\-input**=*fichier*
:   Nom du fichier source à enregistrer dans le fichier produit. Cette
    option ne remplace pas l'argument *fichier-source* : elle change
    seulement le nom stocké dans le fichier objet. Elle n'a pas d'effet si
    la sortie n'est pas un fichier objet, ou avec **\-\-strip**.

**-o**, **\-\-output**=*fichier*
:   Nom du fichier produit. Par défaut, il est tiré du nom du fichier
    source, comme décrit plus haut.

**-s**, **\-\-strip**
:   Ne pas inclure de données inutiles dans le fichier produit. Par défaut,
    **ebfc** ajoute une section **.comment** et un symbole pour le nom du
    fichier source dans la table des symboles. Cette option les retire. Pour
    un exécutable autonome, elle retire aussi la table des en-têtes de
    sections.

**-z**, **\-\-compressed**
:   Lire le fichier source au format Brainfuck compressé (voir plus bas).

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## ÉDITION DE LIENS

Pour appeler un programme Brainfuck compilé depuis un programme C, le
prototype C de la fonction doit être :

    extern void foo(void);

ou, avec l'option **\-\-arg** :

    extern void foo(char *buffer);

Dans ce second cas, le tampon pointé par le paramètre sert d'état initial
du tableau Brainfuck à l'appel de la fonction, et contient son état final au
retour.

## LE LANGAGE BRAINFUCK

Un programme Brainfuck dispose d'un pointeur d'octet implicite, « le
pointeur », qui se déplace librement dans un tableau d'octets initialement
tous à zéro. Le pointeur désigne au départ le début du tableau. Le langage
ne fixe pas la taille du tableau, en général 30 000 octets ou plus ; les
programmes compilés par **ebfc** disposent de 32 768 octets.

Le langage comprend huit commandes, d'un caractère chacune :

    >   incrémenter le pointeur              (++p;)
    <   décrémenter le pointeur              (--p;)
    +   incrémenter l'octet pointé           (++*p;)
    -   décrémenter l'octet pointé           (--*p;)
    .   écrire l'octet pointé                (putchar(*p);)
    ,   lire un octet dans l'octet pointé    (*p = getchar();)
    [   sauter après le ] correspondant si l'octet pointé est nul
                                             (while (*p) {)
    ]   revenir au [ correspondant           (})

Tous les autres caractères du code source sont des commentaires et sont
ignorés. Comme en C, le comportement est indéfini si le pointeur sort du
tableau.

## BRAINFUCK COMPRESSÉ

Il existe un format compressé pour stocker et transmettre des programmes
Brainfuck, qu'**ebfc** lit directement avec l'option **\-\-compressed**.
Chaque commande y est codée sur trois bits :

    +   000      [   100
    -   001      ]   101
    <   010      ,   110
    >   011      .   111

Chaque octet contient une ou plusieurs commandes. Les deux bits de poids fort
choisissent l'une des quatre lectures possibles des six bits de poids
faible :

    Codage       Bits         Traduction
    singleton    00 abc abc   abc
    paire        00 abc def   abc puis def
    triplet      10 ab cd ef  0ab puis 0cd puis 0ef
    répétition   01 abc def   def répété 2 + abc fois (2 à 9)
    répétition   11 abcd ef   0ef répété 2 + abcd fois (2 à 17)

## ERREURS

La compilation échoue avec un message d'erreur si les crochets du programme
ne sont pas équilibrés, ou si leur imbrication dépasse la capacité du
compilateur (fixée arbitrairement à 256 niveaux).

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## AUTEURS

**ebfc** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 1999, 2001, 2021 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
