% elfling-packer(1) Version 1.0 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Minas ^ Calodox
% 2026-11-22

# NOM

elfling-packer - compresse ou décompresse un fichier avec le codeur d'elfling

# SYNOPSIS

**elfling-packer** *fichier*

**elfling-packer** *fichier***.pack**

# DESCRIPTION

**elfling-packer** compresse n'importe quel fichier avec le codeur
arithmétique à modélisation de contexte d'**elfling**(1), et le décompresse.
C'est un outil de test : il montre comment des données se compresseraient
dans une intro, et vérifie que le codeur restitue les données d'origine.

Le mode dépend du nom du fichier :

- si le nom ne contient pas **.pack**, *fichier* est compressé dans
  *fichier***.pack**. La recherche génétique des modèles de contexte affiche
  sa progression, puis la configuration retenue sur la ligne **Params:** ;
- si le nom contient **.pack**, le fichier est décompressé dans un fichier
  dont le nom se termine par **.unpack** au lieu de **.pack** :
  **intro.pack** donne **intro.unpack**.

Les fichiers produits sont écrits à côté du fichier d'entrée et écrasés sans
avertissement. Les données compressées ne peuvent pas dépasser 65526 octets.

Ce programme est installé sous le nom **packer** par le Makefile amont. Il
est renommé **elfling-packer** dans Debian.

# OPTIONS

**elfling-packer** n'a pas d'option.

# CODE DE RETOUR

**0**
:   Le fichier de sortie a été écrit.

**1**
:   Argument manquant, fichier d'entrée illisible ou invalide, données trop
    grandes, ou fichier de sortie impossible à écrire.

# EXEMPLES

Compresser un fichier, le décompresser et comparer le résultat :

    elfling-packer intro.bin
    elfling-packer intro.bin.pack
    cmp intro.bin intro.bin.unpack

# FICHIERS

*fichier***.pack**
:   Fichier compressé : la taille d'origine (32 bits petit-boutiste), le
    nombre de contextes, leurs poids et masques, puis les données compressées.

*fichier***.unpack**
:   Fichier décompressé.

# VOIR AUSSI

**elfling**(1)

# AUTEURS

elfling a été écrit par Minas ^ Calodox. Cette page de manuel a été écrite
par Nicolas HOUDELOT <nicolas@demosdebs.org> avec Claude Opus 5.5, pour le
paquet Debian.

# COPYRIGHT

Copyright 2014 Google Inc. elfling is distributed under the Apache License,
Version 2.0.
