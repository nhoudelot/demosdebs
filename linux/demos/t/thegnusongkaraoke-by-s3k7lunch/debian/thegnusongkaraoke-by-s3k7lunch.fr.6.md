% thegnusongkaraoke-by-s3k7lunch(6) The GNU Song Karaoke | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,s3k7lünch
% 2026-12-03

# NOM
thegnusongkaraoke-by-s3k7lunch - lance The GNU song (RMS) - karaoke de s3k7lünch

# SYNOPSIS
**thegnusongkaraoke-by-s3k7lunch** [**-f** | **\-\-fullscreen** | **-w** | **\-\-window**] [*script*]

**thegnusongkaraoke-by-s3k7lunch** **-h** | **\-\-help**

# DESCRIPTION
**The GNU song (RMS) - karaoke** est un diaporama publié par s3k7lünch en
avril 2002. Il affiche les paroles de la Free Software Song, chantée par
Richard Stallman, sur des dessins et des photos de figures du logiciel
libre. Il a fini 1er de la compétition wild de la Mainframe 2002.

mrtm [Code]
upiom [Code du lecteur de musique]

La démo démarre dans une fenêtre de 640x480. La fenêtre peut être
redimensionnée : l'image garde son ratio 4:3, avec des bandes noires. La
musique est jouée par **mplayer**(1).

# OPTIONS
**-f**, **\-\-fullscreen**
:   Démarre en plein écran.

**-w**, **\-\-window**
:   Démarre dans une fenêtre (par défaut).

**-h**, **\-\-help**
:   Affiche l'aide de la commande et quitte.

*script*
:   Lance un autre script à la place de
    */usr/share/thegnusongkaraoke-by-s3k7lunch/script.txt*. Une ligne de
    script est une commande comme *setimg(fichier.pcx)*,
    *text(mot %surligné% mot)*, *usleep(microsecondes)*,
    *sleep(secondes)* ou *clearscreen(r,v,b)* ; les lignes qui commencent
    par *;* sont des commentaires.

# TOUCHES
**f**
:   Bascule entre plein écran et fenêtre.

**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi.

# FICHIERS
*/usr/share/thegnusongkaraoke-by-s3k7lunch/*
:   Images, police, script et musique de la démo.

# INFOS
https://www.pouet.net/prod.php?which=7534

# BOGUES
Le groupe signale que le script fourni n'est pas synchronisé avec la
musique.

# VOIR AUSSI
**mplayer**(1)

# AUTEURS
La démo a été réalisée par s3k7lünch.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
