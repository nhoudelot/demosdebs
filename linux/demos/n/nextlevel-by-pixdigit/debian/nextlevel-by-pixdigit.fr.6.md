% nextlevel-by-pixdigit(6) Version 1.0 | Manuel de Next Level
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Pixdigit
% 2026-12-02

# NOM
nextlevel-by-pixdigit - lance Next Level, une démo de Pixdigit

# SYNOPSIS
**nextlevel-by-pixdigit** [**\-\-help** | **\-\-interactive**]

# DESCRIPTION
**Next Level** est une démo en raymarching réalisée avec le moteur Godot 3.1
par Pixdigit, publiée en août 2019. Elle a terminé 7e de la compétition PC demo
de l'Evoke 2019. Elle s'affiche en plein écran et demande une carte graphique
rapide.

# OPTIONS
**\-\-help**
:   Affiche l'aide de la commande et quitte.

**\-\-interactive**
:   Mode interactif : les réglages de la dernière scène peuvent être
    modifiés. Le mouvement de la caméra est limité dans la première moitié à
    cause de l'animation.

# TOUCHES
**Échap**
:   Quitte la démo.

En mode interactif :

**Souris**, **w**, **a**, **s**, **d**
:   Tourne et déplace la caméra (touches d'un clavier QWERTY).

**r**, **f**
:   Monte et descend la caméra.

**+**, **-**
:   Change le nombre d'itérations.

**o**, **l**
:   Change le nombre maximal de pas du rayon.

**i**, **k**
:   Change la distance minimale à la surface. Appuyez plusieurs fois sur
    les touches : les maintenir enfoncées n'a pas d'effet.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/nextlevel-by-pixdigit/*
:   Exécutable de la démo (moteur Godot 3.1), lancé depuis ce dossier.

*/usr/share/nextlevel-by-pixdigit/nextlevel_lin.pck*
:   Données de la démo (archive de ressources Godot).

*~/.local/share/godot/app_userdata/Evoke2019/*
:   Dossier créé par le moteur Godot pour les données utilisateur de la démo.

# CRÉDITS
Pixdigit (code, réalisation), Jeremy Blake Leaird-Koch alias
RedMeansRecording (musique), Sora Sagano (police Aileron), ZESSTYPE (police
Black Han Sans).

# VOIR AUSSI
https://www.pouet.net/prod.php?which=82674

# BOGUES
Aucun bogue connu.

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
