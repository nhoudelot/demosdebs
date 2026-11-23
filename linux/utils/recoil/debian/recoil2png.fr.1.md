% recoil2png(1) Version 7.0.0 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-23

## NOM

**recoil2png** - convertit en PNG des images d'ordinateurs rétro

## SYNOPSIS

**recoil2png** [*options*] *fichier* [[*options*] *fichier* ...]

## DESCRIPTION

**recoil2png** convertit au format PNG des images enregistrées dans les
formats d'origine d'anciens ordinateurs. Il fait partie de RECOIL (Retro
Computer Image Library). Si plusieurs fichiers sont indiqués, chacun est
converti séparément.

Il reconnaît plus de 500 formats des ordinateurs suivants : Amiga,
Amstrad CPC, Apple II, Atari 8 bits, Atari Portfolio, Atari ST/TT/Falcon,
BBC Micro, Commodore VIC-20, Commodore 64, Commodore 16/116/Plus4,
Commodore 128, Electronika BK, FM Towns, HP 48, Macintosh 128K, MSX,
NEC PC-80/88/98, Oric, Psion Series 3, SAM Coupé, Sharp X68000, Tandy 1000,
Timex 2048, TRS-80, TRS-80 Color Computer, Vector-06C, ZX81 et ZX Spectrum.
La liste complète se trouve sur <https://recoil.sourceforge.net/formats.html>.

Le format est déterminé par l'extension du nom de fichier : les fichiers
doivent donc porter l'extension qui correspond à leur format.

Certaines images sont composées de plusieurs fichiers : ils doivent porter
le même nom et ne différer que par leur extension. N'indiquez que le nom du
fichier « principal ».

Les options sont traitées de gauche à droite : une option ne s'applique
qu'aux fichiers qui la suivent.

## OPTIONS

**-o** *fichier*, **\--output**=*fichier*
:   Écrit l'image PNG dans *fichier*. Cette option ne s'applique qu'au
    fichier d'entrée suivant. Sans elle, le nom du fichier d'entrée est
    repris, avec son extension remplacée par **.png**.

**\--pal**
:   Émule le standard vidéo PAL si cela a un sens pour le format. C'est le
    comportement par défaut.

**\--ntsc**
:   Émule le standard vidéo NTSC si cela a un sens pour le format.

**-p** *fichier*, **\--palette**=*fichier*
:   Utilise la palette RVB de *fichier* pour les images Atari 8 bits,
    Commodore 64 ou Commodore 16/116/Plus4. Une palette Atari 8 bits doit
    faire 768 octets et porter l'extension **.act** ou **.pal**. Une
    palette Commodore 64 ou 16 doit être un fichier texte au format de
    palette de VICE, avec l'extension **.vpl**.

**-h**, **\--help**
:   Affiche un message d'aide.

**-v**, **\--version**
:   Affiche la version.

## CODE DE RETOUR

**0** si tous les fichiers ont été convertis, **1** si un fichier n'a pas
pu être lu, décodé ou écrit, si une option est inconnue, ou si aucun
fichier n'est indiqué.

## EXEMPLES

Convertir une image Degas Elite en *picture.png* :

    recoil2png picture.pi1

Convertir une image Atari 8 bits avec les couleurs NTSC en choisissant le
nom du fichier de sortie :

    recoil2png --ntsc -o title.png title.mic

## VOIR AUSSI

**gimp**(1), <https://recoil.sourceforge.net/>

## AUTEURS

RECOIL a été écrit par Piotr Fusik \<fox@scene.pl\>.

Cette page de manuel a été écrite par Claude Opus 5.5
\<noreply@anthropic.com\> pour le paquet Debian, et relue par Nicolas
HOUDELOT \<nicolas@demosdebs.org\>.

## COPYRIGHT

Copyright (C) 2009-2026 Piotr Fusik.

RECOIL is licensed under the MIT License.
