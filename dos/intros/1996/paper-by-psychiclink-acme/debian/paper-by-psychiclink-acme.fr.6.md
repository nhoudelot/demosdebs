% paper-by-psychiclink-acme(6) Paper | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Link & Acme
% 2026-12-03

# NOM
paper-by-psychiclink-acme - lance l'intro MS-DOS Paper de Psychic Link et Acme dans DOSBox-X

# SYNOPSIS
**paper-by-psychiclink-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Paper** est une intro 64k pour MS-DOS réalisée par Statix de Psychic
Link, avec une musique de Vic d'Acme. Elle a gagné la compétition
d'intros 64k PC de la Wired 1996. La musique est jouée sur une Gravis
UltraSound.

Code, graphismes et design : Statix. Musique : Vic. Mode protégé : Tran.

**paper-by-psychiclink-acme** lance l'intro dans DOSBox-X, avec une
Gravis UltraSound émulée et la vitesse du processeur au maximum.
DOSBox-X se ferme à la fin de l'intro.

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
    **PAPER** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/paper-by-psychiclink-acme/PAPER.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/paper-by-psychiclink-acme/paper-by-psychiclink-acme.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/paper-by-psychiclink-acme/PAPER.NFO*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=75

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Statix (Psychic Link) et Vic (Acme).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
