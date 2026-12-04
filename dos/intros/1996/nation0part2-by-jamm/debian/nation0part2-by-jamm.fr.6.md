% nation0part2-by-jamm(6) Nation Zero 2 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jamm
% 2026-12-03

# NOM
nation0part2-by-jamm - lance l'intro MS-DOS Nation Zero 2 de Jamm dans DOSBox-X

# SYNOPSIS
**nation0part2-by-jamm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Nation Zero 2: "The Arrival"** est une intro 64k pour MS-DOS réalisée
par le groupe finlandais Jamm, publiée le 16 août 1996. Elle a fini 3e
de la compétition d'intros 64k PC de l'Assembly 1996. La musique est
jouée sur une Gravis UltraSound par le lecteur de Penguin/A-Men.

Code : Galvados. Design : Visualize. Musique : Dune.

**nation0part2-by-jamm** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. L'intro
calcule d'abord ses données (« Evaluating highly complex equations »)
pendant quelques secondes. DOSBox-X se ferme à la fin de l'intro.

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
    **NATION2** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/nation0part2-by-jamm/NATION2.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/nation0part2-by-jamm/nation0part2-by-jamm.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/nation0part2-by-jamm/NATION2.TXT*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=1367

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Jamm.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
