% mindexpanding-by-melondezign(6) Version 1.0+6 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Melon Dezign
% 2026-12-06

# NOM
mindexpanding-by-melondezign - lanceur de l'intro Amiga Mind Expanding de Melon Dezign

# SYNOPSIS
**mindexpanding-by-melondezign** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Mind Expanding** est une intro pour Amiga de Melon Dezign, classée
22e de la compétition de démos Amiga de The Party 1993. Elle a été
réalisée par Schmoovy-Schmoov et Walt, qui a aussi adapté « I'm a Man »
du Spencer Davis Group pour la musique.

**mindexpanding-by-melondezign** lance l'intro avec **fs-uae**(1). La
machine émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et
l'intro est lue sur un second disque dur, en lecture seule (*DH1.zip*).
Quand l'intro se termine, fs-uae est fermé.

L'intro commence par un écran de texte : appuyez sur le bouton gauche
de la souris pour continuer.

Par défaut, l'intro tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance l'intro en plein écran. C'est le mode par défaut.

**\--window**
:   Lance l'intro dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**Bouton gauche de la souris**
:   Quitte le premier écran de texte.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/mindexpanding-by-melondezign/mindexpanding-by-melondezign.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/mindexpanding-by-melondezign/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=4433>

# AUTEURS
Mind Expanding a été réalisée par Melon Dezign.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
