% neandertaler(6) Version 1.0 | Manuel de Nean der taler
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Macaw,Prat,Marq
% 2026-11-26

# NOM
**neandertaler** - lance Nean der taler, intro 64k classée 2e à The Party 2000

# SYNOPSIS
**neandertaler** [**-f**|**\--fullscreen**] [**-w**|**\--window**] [**-h**|**\--help**]

# DESCRIPTION
**Nean der taler** est une intro 64k sortie à The Party 2000, en
décembre 2000, où elle a fini 2e de la compétition intro 64k.

Macaw/Non Alien Nature 5 : code. Prat/Bypass : musique. Marq/Fit : portage Unix.

Le paquet Debian utilise un portage SDL2 de la version Unix : l'intro
s'ouvre par défaut dans une fenêtre redimensionnable et garde toujours
son ratio 4:3 d'origine, avec des bandes noires si nécessaire.

# OPTIONS
**-f**, **\--fullscreen**
:   Démarre en plein écran.

**-w**, **\--window**
:   Démarre dans une fenêtre (par défaut).

**-h**, **\--help**
:   Affiche un court message d'aide, puis quitte.

# TOUCHES
**f**, **Espace**
:   Bascule entre plein écran et fenêtre.

**Échap**, **q**
:   Quitte l'intro. Fermer la fenêtre la quitte aussi.

# FICHIERS
*/usr/share/neandertaler/data/*
:   Images et musique (far_away.xm) de l'intro.

# BOGUES
L'intro ne s'arrête pas d'elle-même à la fin de la musique.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=1225

# AUTEURS
Macaw, Prat et Marq ont écrit l'intro et son portage Unix.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
