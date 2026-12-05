% codliveroild-by-damones(6) Cod Liver Oil | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damones
% 2026-12-05

# NOM
codliveroild-by-damones - lance la démo MS-DOS Cod Liver Oil de Damones dans DOSBox-X

# SYNOPSIS
**codliveroild-by-damones** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Cod Liver Oil** (« huile de foie de morue ») est une démo pour MS-DOS
réalisée par le groupe finlandais Damones pour la compétition de démos
PC non accélérées de l'Assembly 1999, où elle a fini 2e. Son nom vient
de sa bande-son. La musique est jouée par MIDAS sur une Gravis
UltraSound ou une Sound Blaster.

Programmation : Kaarlo, Karva. Bande-son : Krisse. Design et gestion du
projet : Kakka. Aussi : K4.

**codliveroild-by-damones** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 24 Mo de mémoire et la vitesse du processeur au
maximum. DOSBox-X se ferme à la fin de la démo.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer. Tapez
    **KUHA** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/codliveroild-by-damones/KUHA.EXE*
:   L'exécutable MS-DOS de la démo, avec ses scènes 3D (*\*.3DS*) et sa
    musique (*FISHLIME.XM*).

*/usr/share/codliveroild-by-damones/codliveroild-by-damones.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=2416

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Damones.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
