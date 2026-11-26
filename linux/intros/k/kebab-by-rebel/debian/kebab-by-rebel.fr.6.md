% kebab-by-rebel(6) Version 1.0+2 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rebel
% 2026-11-26

# NOM
kebab-by-rebel - Kebab, une intro en mode texte de Rebel

# SYNOPSIS
**kebab-by-rebel**

# DESCRIPTION
**Kebab** est une intro Linux en mode texte de Rebel (code), sur une
musique de Jallabert, sortie en juillet 2006. Elle s'est classée 3e de
la compétition « combined demo » de la Birdie 2006 (Suède).

Toute l'intro est dessinée dans le terminal avec les séquences
d'échappement ANSI des couleurs : plasmas, feu, feux d'artifice, vers,
un homme qui fait le moonwalk et un scroller sinusoïdal, sur deux
modules XM joués avec SDL2_mixer. Elle dure environ deux minutes et
demie, puis l'écran de fin reste affiché pendant que la musique
s'éteint en fondu.

Lancez-la dans un terminal en couleurs d'au moins 80 colonnes et
24 lignes : seule la zone 80x24 en haut à gauche est utilisée. Lancée
depuis le menu du bureau, elle s'ouvre dans l'émulateur de terminal
par défaut.

# OPTIONS
Le programme n'a pas d'option.

# TOUCHES
**Ctrl+C**
:   Quitte l'intro. Les couleurs et le curseur du terminal sont
    restaurés.

# FICHIERS
*/usr/share/kebab-by-rebel/*
:   Images ASCII (*grafik/*) et modules de musique (*kebab.xm*,
    *knark.xm*).

# BOGUES
Un terminal plus petit que 80x24 fait défiler l'image et la brouille.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=52832

# AUTEURS
Kebab a été écrite par Rebel, sur une musique de Jallabert.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
