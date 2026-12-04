% palikka-by-moottori(6) Palikka | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moottori
% 2026-12-03

# NOM
palikka-by-moottori - lance l'intro MS-DOS Palikka de Moottori dans DOSBox-X

# SYNOPSIS
**palikka-by-moottori** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Palikka** est une intro 64k pour MS-DOS réalisée par le groupe
finlandais Moottori, présentée à l'Assembly 1996, où elle a fini 4e de
la compétition d'intros 64k PC. Elle tourne en mode texte, avec
seulement 5 caractères différents et la palette standard de 16
couleurs. La musique est jouée par le MIDAS Sound System, qui gère la
Gravis UltraSound, la Sound Blaster, la Pro Audio Spectrum et le
Windows Sound System.

Code et graphismes : Fingers. Code supplémentaire : Jake. Musique :
Zptb0.

**palikka-by-moottori** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de l'intro.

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
    **TEXTDEMO** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/palikka-by-moottori/TEXTDEMO.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/palikka-by-moottori/palikka-by-moottori.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/palikka-by-moottori/MOOTTORI.NFO*
:   La présentation du groupe publiée avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=4744

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Moottori.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
