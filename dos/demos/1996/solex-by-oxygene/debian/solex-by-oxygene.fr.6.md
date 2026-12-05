% solex-by-oxygene(6) Solex | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Oxygene
% 2026-12-05

# NOM
solex-by-oxygene - lance l'intro MS-DOS Solex d'Oxygene dans DOSBox-X

# SYNOPSIS
**solex-by-oxygene** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Solex**, « how to draw a line (part 2) », est une intro pour MS-DOS
réalisée par le groupe français Oxygene. Elle était d'abord prévue pour
la compétition d'intros de la Wired 1996, et a été publiée en novembre
1996 avec quelques améliorations graphiques, comme dernière production
du groupe. Sa musique, « Oddity », est jouée par le MIDAS Sound System
0.50a.

Code : Oxbab. Graphismes 3D : Spiral, Mon. Musique : Clawz.

**solex-by-oxygene** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. L'intro affiche d'abord le menu de configuration de MIDAS : le
lanceur garde la carte détectée et choisit la sortie 16 bits stéréo
avec la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à la fin
de l'intro.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer. Tapez
    **O_SOLEX** pour la lancer, puis répondez au menu de MIDAS.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/solex-by-oxygene/O_SOLEX.EXE*
:   L'exécutable MS-DOS de l'intro, avec l'extendeur DOS/32A.

*/usr/share/solex-by-oxygene/ODDITY.XM*
:   La musique de l'intro.

*/usr/share/solex-by-oxygene/solex-by-oxygene.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/solex-by-oxygene/SOLEX.TXT*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=3036

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Oxygene. This product uses DOS/32 Advanced
DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
