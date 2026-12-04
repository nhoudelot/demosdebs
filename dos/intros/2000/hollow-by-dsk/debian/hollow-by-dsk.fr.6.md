% hollow-by-dsk(6) Hollow | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,dSK!
% 2026-12-04

# NOM
hollow-by-dsk - lance l'intro MS-DOS Hollow de dSK! dans DOSBox-X

# SYNOPSIS
**hollow-by-dsk** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Hollow** est une intro 64k pour MS-DOS réalisée par le groupe espagnol
dSK!. Elle a fini 3e de la compétition d'intros 64k de la Fallas Party
2000. Il s'agit de la version de la party. La musique demande une
Gravis UltraSound.

Code : Shine. Musique : Acidbeat.

**hollow-by-dsk** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée, 64 Mo de mémoire et la vitesse du processeur au
maximum. DOSBox-X se ferme à la fin de l'intro.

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
    **HOLLOW** pour la lancer. La version Sound Blaster se lance avec
    **CD SB** puis **HOLLOWSB**.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/hollow-by-dsk/HOLLOW.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/hollow-by-dsk/Sb/HOLLOWSB.EXE*
:   La version Sound Blaster de l'intro, avec sa musique *HOLLOW.XM*.

*/usr/share/hollow-by-dsk/hollow-by-dsk.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/hollow-by-dsk/HOLLOW.NFO*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=539

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par dSK!.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
