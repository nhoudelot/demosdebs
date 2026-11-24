% shader_minifier(1) Version 1.6.1 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Laurent Le Brun
% 2026-11-24

## NOM

**shader_minifier** - réduire et obscurcir le code des shaders GLSL ou HLSL

## SYNOPSIS

**shader_minifier** [*options*] *fichier*...

**shader_minifier** **--help**|**--version**

**mono /usr/bin/shader_minifier.exe** [*options*] *fichier*...

## DESCRIPTION

**shader_minifier** réduit la taille des shaders GLSL et HLSL sans changer
leur comportement. Il a été écrit pour la demoscene, afin de faire tenir les
shaders des intros 4k et 64k, mais il convient aussi à WebGL, aux jeux et à
d'autres applications.

Il supprime les espaces, les commentaires et les parenthèses inutiles, insère
en ligne les fonctions, les variables et les constantes, simplifie les
expressions constantes, regroupe les déclarations et renomme les
identifiants. Quand plusieurs fichiers sont donnés, ils sont réduits ensemble
et les noms externes (uniforms, entrées, sorties) sont renommés de la même
façon dans tous les fichiers.

Par défaut, le résultat est écrit dans *shader_code.h* sous la forme d'un
en-tête C qui définit une variable par shader, et des lignes **#define** qui
donnent le nouveau nom de chaque valeur externe. Le nom de fichier **-** lit
un shader sur l'entrée standard.

Les commentaires **//[** et **//]** protègent une partie d'un shader : le code
compris entre eux est recopié tel quel, à part les espaces.

*/usr/bin/shader_minifier.exe* est un lien vers l'assembly .NET elle-même,
gardé sous son nom amont pour les scripts de compilation existants. Lancez-la
avec **mono**, ou directement quand la prise en charge binfmt_misc des
programmes CLI est active.

## OPTIONS

**-o**, **--output** *fichier*
:   Choisit le fichier de sortie (par défaut : *shader_code.h*). Utilisez
    **-** pour écrire sur la sortie standard.

**--format** *format*
:   Choisit le format de sortie :
    **text** (seulement le code du shader),
    **indented** (le code, indenté pour être lisible),
    **c-variables** (en-tête C avec une variable par shader, par défaut),
    **c-array** (en-tête C à inclure dans l'initialisation d'un tableau),
    **js** (une variable JavaScript par shader),
    **nasm** (données NASM),
    **rust** (constantes Rust) ou
    **json**.

**--hlsl**
:   Lit du code HLSL (GLSL par défaut).

**--field-names** *ensemble*
:   Choisit le nom des composantes des vecteurs dans la sortie : **rgba**,
    **xyzw** (par défaut) ou **stpq**. Une autre valeur peut améliorer le taux
    de compression.

**--preserve-externals**
:   Ne renomme pas les valeurs externes (par exemple les uniforms).

**--preserve-all-globals**
:   Ne renomme ni les fonctions ni les variables globales. Implique
    **--preserve-externals**.

**--no-renaming**
:   Ne renomme rien.

**--no-renaming-list** *noms*
:   Liste, séparée par des virgules, des fonctions à préserver, en plus de
    **main** et **mainImage**, qui sont toujours préservées.

**--no-overloading**
:   En renommant les fonctions, n'introduit pas de nouvelles surcharges.

**--no-inlining**
:   N'insère pas automatiquement en ligne les variables et les fonctions.

**--aggressive-inlining**
:   Insère les constantes en ligne de façon agressive. La sortie peut
    diminuer grâce à une meilleure évaluation des constantes. Elle peut aussi
    augmenter à cause des constantes répétées, mais cette redondance réduit
    souvent la taille après compression. Sans effet avec **--no-inlining**.

**--no-sequence**
:   N'utilise pas l'astuce de l'opérateur virgule.

**--no-remove-unused**
:   Ne supprime pas le code inutilisé.

**--move-declarations**
:   Déplace les déclarations pour les regrouper.

**--preprocess**
:   Évalue les directives du préprocesseur et développe les macros :
    **#define** et **#undef**, macros avec paramètres, et conditions (**#if**,
    **#ifdef**, **#ifndef**, **#elif**, **#else**). Le code mort est
    supprimé. Les macros qui commencent par **GL_** ou **\_\_** sont laissées
    au compilateur de shaders. Les opérateurs **#** et **##** et les macros
    variadiques ne sont pas gérés.

**-D** *nom*[**=***valeur*]
:   Avec **--preprocess**, définit une macro (par exemple **-D DEBUG=0** ou
    **-D FAST**, qui veut dire **FAST=1**). Peut être donnée plusieurs fois.

**--preprocess-no-expand** *noms*
:   Avec **--preprocess**, liste, séparée par des virgules, des macros à
    garder dans la sortie au lieu de les développer. Leur valeur sert quand
    même à évaluer les conditions.

**--export-kkp-symbol-maps**
:   Écrit les tables de symboles kkpView à côté de chaque fichier d'entrée,
    avec l'extension *.sym*.

**--readable-output** *fichier*
:   Écrit aussi dans *fichier* le code avant renommage, au format indenté
    (la même sortie que **--no-renaming --format indented**).

**-v**, **--verbose**
:   Affiche des informations supplémentaires.

**--debug**
:   Affiche encore plus d'informations, comme chaque transformation
    appliquée.

**--version**
:   Affiche la version et quitte.

**--help**
:   Affiche la liste des options et quitte.

## ENVIRONNEMENT

**MINIFIER_DEBUG**
:   La valeur **yes** a le même effet que **--debug**.

## CODE DE RETOUR

**0** en cas de succès, **1** en cas d'erreur d'analyse, d'erreur
d'utilisation ou d'erreur d'entrée-sortie.

## EXEMPLES

Réduire le shader d'une intro 4k dans un en-tête C :

    shader_minifier -o shader_code.h fragment.glsl

Réduire tous les shaders d'une intro 64k dans un tableau :

    shader_minifier --format c-array -o shaders.h *.frag

Obtenir un remplaçant direct d'un shader, en gardant le nom des uniforms :

    shader_minifier --format text --preserve-externals -o file_opt.glsl file.glsl

## FICHIERS

*/usr/share/doc/shader-minifier/README.md.gz*
:   Documentation amont, avec des conseils pour les intros 4k et 64k (en
    anglais).

*/usr/share/doc/shader-minifier/TRANSFORMATIONS.md.gz*
:   Liste des transformations appliquées au code (en anglais).

## BOGUES

Certaines transformations ne sont pas totalement sûres et peuvent casser un
shader dans des cas particuliers. Vérifiez la sortie, et signalez les bogues
sur <https://github.com/laurentlb/Shader_Minifier/issues>.

## VOIR AUSSI

<https://github.com/laurentlb/Shader_Minifier>,
<https://ctrl-alt-test.fr/minifier/> (version en ligne)

## AUTEURS

Shader Minifier a été écrit par Laurent Le Brun.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2013-2026 Laurent Le Brun. Distributed under the Apache
License, version 2.0. The program also contains Argu, FParsec and FSharp.Core;
see */usr/share/doc/shader-minifier/copyright*.
