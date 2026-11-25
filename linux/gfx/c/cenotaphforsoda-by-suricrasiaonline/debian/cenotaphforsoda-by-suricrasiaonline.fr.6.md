% cenotaphforsoda-by-suricrasiaonline(6) Version 1.0 | Manuel de Cenotaph for Soda
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Suricrasia Online
% 2026-11-25

# NOM

cenotaphforsoda-by-suricrasiaonline - graphisme procédural 4k de Suricrasia Online

# SYNOPSIS

**cenotaphforsoda-by-suricrasiaonline**

# DESCRIPTION

**Cenotaph for Soda** est une image procédurale 4k de Suricrasia Online,
présentée à la Revision 2018 en avril 2018, où elle s'est classée 4e de
la compétition « 4k procedural gfx ».

Un lanceur de rayons en GLSL calcule une seule image fixe : des
bouteilles de soda couchées dans des cercueils translucides, avec des
épitaphes dessinées par Cairo. L'image est affichée en plein écran ;
l'écran passe en 1920x1080 quand ce mode vidéo existe, et le mode
précédent est rétabli en quittant.

Appuyez sur **Échap** pour quitter.

Ce paquet compile un exécutable normal depuis les sources, à la place de
la version 4k compressée de la party.

# OPTIONS

Le programme n'a pas d'option.

# ENVIRONNEMENT

**DISPLAY**
:   L'affichage X à utiliser.

# BOGUES

La démo demande un pilote OpenGL 4.5. Le canevas fait toujours
1920x1080 : sur un écran plus petit, seule une partie de l'image est
visible.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=75770

https://suricrasia.online/demoscene/cenotaph.html

# AUTEURS

blackle mori (Suricrasia Online) : code, graphismes.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
