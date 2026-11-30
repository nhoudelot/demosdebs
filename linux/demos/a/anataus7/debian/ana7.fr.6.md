% ana7(6) Version 1.0 | Manuel utilisateur d'Anataus 7
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-11-30

# NOM
**ana7** - Anataus 7, démo de Fit

# SYNOPSIS
**ana7**

# DESCRIPTION
**Anataus 7** est une démo de Fit, sortie à l'Assembly 2000.

Le programme doit être lancé depuis un terminal : il demande d'abord le
périphérique audio, puis le mode vidéo, sur son entrée standard.

# OPTIONS
Ce programme n'a pas d'options.

# BOGUES
Le son passe par OSS (*/dev/dsp*). Quand ce périphérique n'existe pas, la démo
ne peut être jouée que sans son ; le paquet **osspd** le fournit.

L'exécutable est celui fourni par l'amont, pour i386.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=992>

# AUTEURS
Code de Pete et Marq, musique de yzi.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
