% dawn-by-jamm(6) Dawn | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jamm
% 2026-12-03

# NOM
dawn-by-jamm - lance l'intro MS-DOS Dawn de Jamm dans DOSBox-X

# SYNOPSIS
**dawn-by-jamm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Dawn** est une intro 64k pour MS-DOS réalisée par le groupe finlandais
Jamm. Elle a gagné la compétition d'intros 64k PC de la Juhla 3 pii
(Juhla 1996). Elle demande une Gravis UltraSound.

Code : Galvados. Graphismes : Visualize. Musique : Dune.

**dawn-by-jamm** lance l'intro dans DOSBox-X, avec une Gravis UltraSound
émulée et la vitesse du processeur au maximum. DOSBox-X se ferme à la
fin de l'intro.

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
    **DAWN** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/dawn-by-jamm/DAWN.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/dawn-by-jamm/dawn-by-jamm.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=2553

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Jamm.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
