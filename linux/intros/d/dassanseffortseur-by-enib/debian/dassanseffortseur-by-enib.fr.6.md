% dassanseffortseur-by-enib(6) Version 1.0 | Manuel de Das Sanseffortseur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,lamogui
% 2026-11-25

# NOM

dassanseffortseur-by-enib - intro 64k de lamogui (ENIB)

# SYNOPSIS

**dassanseffortseur-by-enib**

# DESCRIPTION

**Das Sanseffortseur** est une intro 64k de Julien De Loor (lamogui),
étudiant à l'école d'ingénieurs ENIB, présentée à l'API8 en juin 2016,
où elle s'est classée 2e de la compétition « PC 64k ». C'était sa
première démo.

Les scènes sont calculées par raymarching dans des shaders GLSL. La
musique, composée par Pierre De Loor, est jouée en temps réel par le
synthétiseur Tunefish 4 de Brain Control. Le titre fait référence à
l'ascenseur appelé « sanseffortseur » dans le film *Astérix & Obélix :
Mission Cléopâtre*.

Un lanceur GTK s'ouvre d'abord. Il permet de choisir la résolution (de
426x240 à 1920x1200, 426x240 par défaut), le mode plein écran et
l'anticrénelage FXAA. Cliquez sur **Demo !** pour lancer la démo, ou sur
**Die !** pour quitter. En plein écran, la démo prend la taille de
l'écran.

Appuyez sur **Échap** pour quitter la démo.

Ce paquet compile la démo depuis les sources, avec la V-Sync activée.

# OPTIONS

Le programme n'a pas d'option propre. Les options standard de GTK,
comme **\-\-display**, sont acceptées.

# ENVIRONNEMENT

**DISPLAY**
:   L'affichage X à utiliser.

# BOGUES

La démo demande un pilote OpenGL 2.1 (GLSL 1.20) et une sortie audio
reconnue par RtAudio (ALSA, PulseAudio ou JACK). Sans périphérique
audio, la démo s'arrête aussitôt, car l'animation suit la musique.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=67607

/usr/share/doc/dassanseffortseur-by-enib/readme.nfo

# AUTEURS

Julien De Loor (lamogui) : code et outil.

Pierre De Loor : musique.

Brain Control : synthétiseur Tunefish 4.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
