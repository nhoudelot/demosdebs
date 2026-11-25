% internationalshipping-by-suricrasiaonline(6) Version 1.0 | Manuel d'International Shipping
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Suricrasia Online
% 2026-11-25

# NOM

internationalshipping-by-suricrasiaonline - graphisme procédural 4k de Suricrasia Online

# SYNOPSIS

[**SAMPLES**=*nombre*] **internationalshipping-by-suricrasiaonline**

# DESCRIPTION

**International Shipping** est une image procédurale 4k de Suricrasia
Online, présentée à la Revision 2019 en avril 2019, où elle a remporté la
compétition « 4k procedural gfx ».

Un lanceur de rayons stochastique (path tracer) en GLSL calcule, ligne
après ligne, un bateau en papier qui flotte sur un océan généré avec
FFTW. L'image est affichée dans une fenêtre GTK plein écran, et le temps
de rendu est affiché sur la sortie standard à la fin.

Appuyez sur **Échap** pour quitter.

Ce paquet compile un exécutable normal depuis les sources, à la place de
la version 4k compressée de la party.

# OPTIONS

Le programme n'a pas d'option ; voir **ENVIRONNEMENT**.

# ENVIRONNEMENT

**SAMPLES**
:   Nombre d'échantillons par pixel (1000 par défaut). Plus il y a
    d'échantillons, moins l'image est bruitée, mais plus le rendu est
    long. Temps mesurés par l'auteur avec une Quadro K1000M : 1
    échantillon 0,9 s, 10 échantillons 2,9 s, 100 échantillons 17,2 s,
    1000 échantillons 165,6 s ; avec une GTX 980 Ti : 1,2 s, 1,3 s,
    2,3 s, 12,2 s.

    Exemple : **SAMPLES=10 internationalshipping-by-suricrasiaonline**

# BOGUES

La démo demande un pilote OpenGL 4.3. Le canevas fait toujours
1920x1080 : rien n'est dessiné quand la fenêtre fait moins de 1920 pixels
de large.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=81049

https://suricrasia.online/demoscene/shipping.html

# AUTEURS

blackle mori (Suricrasia Online) : graphismes, code.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
