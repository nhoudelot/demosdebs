% suitafutura-by-liberty(6) Suita Futura | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Liberty
% 2026-12-05

# NOM
suitafutura-by-liberty - lance la démo MS-DOS Suita Futura de Liberty dans DOSBox-X

# SYNOPSIS
**suitafutura-by-liberty** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Suita Futura** est une démo pour MS-DOS réalisée par le groupe polonais
Liberty, en trois parties : Titan, Lithium et Cobalt. Sa version
préliminaire a fini 2e de la compétition de démos PC de la Gravity 1998.
Il s'agit de la version finale, publiée en août 1999.

Code : Cheo et Jilt. Musique : Rav. Graphismes : Grass. Mondes 3D :
Horn. La musique est jouée par l'Indoor Music System de Niklas Beisert
et pascal.

**suitafutura-by-liberty** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 24 Mo de mémoire et la vitesse du processeur au
maximum. À l'écran de configuration de l'Indoor Music System, le lanceur
appuie deux fois sur **Entrée** pour démarrer la démo avec la Gravis
UltraSound. À la fin, la démo affiche le logo de Liberty jusqu'à un
appui sur **Échap**, puis DOSBox-X se ferme.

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
    **SUITA** pour la lancer, puis appuyez deux fois sur **Entrée** à
    l'écran de configuration du système sonore (ou choisissez une autre
    carte son).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/suitafutura-by-liberty/SUITA.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/suitafutura-by-liberty/\*.UDF*, *\*.XM*, *LADIES/*
:   Les données des trois parties et leur musique.

*/usr/share/suitafutura-by-liberty/suitafutura-by-liberty.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/suitafutura-by-liberty/SUITA.NFO*, *LIBERTY.NFO*
:   Les textes publiés avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=15346

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Liberty.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
