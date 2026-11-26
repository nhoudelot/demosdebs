% metachronie-by-mirage(6) Metachronie | Jeux et démos
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Mirage
% 2026-11-26

# NOM
metachronie-by-mirage - lance Metachronie, une intro 8k de Mirage

# SYNOPSIS
**metachronie-by-mirage** [**\-\-help**]

# DESCRIPTION
Metachronie est une intro 8k sortie par Mirage en février 2013.
Elle a fini 1re de la compétition d'intros PC à la Payback 2013.

urs [Code]
Topy44 [Musique, Graphismes]

L'intro a été écrite pour OpenDingux sur la console portable Dingoo A320
(écran de 320x240). Ce paquet lance la version Linux x86-64 publiée avec elle.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# TOUCHES
**Échap**
:   Quitte.

**Espace**
:   Passe au motif (pattern) suivant de la musique, et à la scène correspondante.

**Retour arrière**
:   Revient au motif précédent de la musique.

# ENVIRONNEMENT
**SDL12COMPAT_WINDOW_SCALING**
:   Facteur d'agrandissement de la fenêtre utilisé par sdl12-compat. Le
    lanceur le fixe à 3 (fenêtre de 960x720) s'il n'est pas déjà défini.

# INFOS
https://www.pouet.net/prod.php?which=60971

Topy44 précise (en anglais) :

* Platform is OpenDingux (Linux-based) running on a Dingoo A320 (Chinese
  handheld console)
* 336Mhz MIPS, no GPU or other fancy stuff though
* Was supposed to be 4k, but couldn't quite make it fit, so it became 7.5k-ish
* Depends on libmodplug
* 100% Partyprod, code and music entirely made during Payback
* Was released as Wild, but was merged into the PC Introcompo as it was the
  only Wild entry

# BOGUES
Fermer la fenêtre ne quitte pas l'intro : appuyez sur Échap.

L'exécutable est corrigé pendant la construction du paquet : sa fonction
audio lisait un registre non initialisé et restait muette avec sdl12-compat
(voir /usr/share/doc/metachronie-by-mirage/README.Debian).

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
