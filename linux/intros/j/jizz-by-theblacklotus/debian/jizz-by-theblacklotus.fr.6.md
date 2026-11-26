% jizz-by-theblacklotus(6) Version 1.0 | Jeux
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-11-26

# NOM
**jizz-by-theblacklotus** - lance l'intro 64 Ko Jizz de The Black Lotus

# SYNOPSIS
**jizz-by-theblacklotus** [**--help**]

# DESCRIPTION
**Jizz** est une intro 64 Ko réalisée par *The Black Lotus* pour la demoparty
Wired'97 en 1997, où elle a remporté la compétition d'intros 64k PC.

La démo requiert un processeur 486DX et un affichage 320×200 en 15 ou 16 bits
par pixel. Pour des performances optimales, un processeur iP166 ou plus rapide
est recommandé, accompagné d'une carte son GUS avec 1 Mo de RAM et le support
VBE 2.0 avec accès linéaire au framebuffer (LFB).

Ce paquet Debian/Ubuntu exécute la démo à l'aide de l'émulateur **ixalance**(1).

# OPTIONS
**--help**
:   Affiche les informations d'utilisation et quitte.

# CODE DE RETOUR
**0**
:   Succès.

**1**
:   Argument invalide ou erreur d'utilisation.

# FICHIERS
*/usr/share/jizz-by-theblacklotus/JIZZ.IXA*
:   Archive de la démo utilisée par l'émulateur ixalance.

*/usr/share/doc/jizz-by-theblacklotus/JIZZ.DOC*
:   Fichier d'information d'origine de l'intro (crédits, salutations, licence).

# VOIR AUSSI
**ixalance**(1), <https://www.pouet.net/prod.php?which=2>

# BOGUES
Aucun bogue connu. Merci de signaler tout bogue au responsable du paquet Debian.

# AUTEUR
Jizz a été réalisée par The Black Lotus : Jace (code, design, graphismes,
compresseur JPEG), Probe (musique, compresseur MP4), Nix (moteur vectoriel,
blobs), Ballein (code VESA) et Sjaak/TRP (logo « jizz »).

Packaged for Debian/Ubuntu by Nicolas HOUDELOT \<nicolas@demosdebs.org\>

Cette page de manuel a été mise à jour par Claude Opus 5.5
\<noreply@anthropic.com\> pour le paquet Debian, et relue par Nicolas
HOUDELOT \<nicolas@demosdebs.org\>.

# COPYRIGHT
Copyright 1997 The Black Lotus. Copie et diffusion libres pour un usage non
commercial uniquement, sous forme complète et non modifiée ; voir JIZZ.DOC.
