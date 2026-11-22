% infect(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**infect** - insère du code malveillant dans un exécutable existant

## SYNOPSIS

**infect** *fichier*

## DESCRIPTION

**infect** modifie un fichier exécutable en y insérant du code qui s'exécute
avant le programme d'origine et qui crée un programme **/bin/sh**
set-user-ID.

**infect** ne traite que les exécutables ELF 64 bits pour l'architecture
x86-64, car le code inséré est du code machine x86-64.

Ce programme est un exemple pédagogique du fonctionnement d'un virus : ne
l'utilisez que sur des copies de fichiers qui vous appartiennent.

## OPTIONS

Aucune.

## NOTES

Pour réduire la taille du code à insérer, **infect** s'appuie sur plusieurs
particularités non portables des exécutables ELF de Linux. Rien ne garantit
donc qu'il fonctionne avec les futures versions du noyau Linux. Mais
**infect** est fait pour que l'on lise son code source plus que pour être
utilisé.

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## AUTEURS

**infect** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
