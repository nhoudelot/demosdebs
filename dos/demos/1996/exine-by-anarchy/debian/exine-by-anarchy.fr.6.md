% exine-by-anarchy(6) Exine | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Anarchy
% 2026-12-05

# NOM
exine-by-anarchy - lance la démo MS-DOS Exine d'Anarchy dans DOSBox-X

# SYNOPSIS
**exine-by-anarchy** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Exine** est une démo pour MS-DOS réalisée par le groupe Anarchy pour
la Volcanic 1996, où elle a fini 2e de la compétition de démos
combinée. Elle tourne sur l'« Extended Operating System » 2.19
d'Anarchy (mode protégé, lecteur de musique et décompresseur), et sa
musique demande une Gravis UltraSound.

Code : Ice (Daniel Groth). Musique : Tom.

**exine-by-anarchy** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum, avec la ligne de commande de RUNME.BAT (**EXINE /debug0**).
Après le chargement, la démo demande le type d'écran (« Tritube
Projector » ou « Usual Monitor ») : le lanceur répond **B** (Usual
Monitor) avec la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se ferme
à la fin de la démo.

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
    **EXINE /debug0** pour la lancer, puis **B** à la question sur
    l'écran.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/exine-by-anarchy/EXINE.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/exine-by-anarchy/exine-by-anarchy.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/exine-by-anarchy/RUNME.BAT*
:   Le fichier de commandes publié avec la démo, avec ses notes.

# INFOS
https://www.pouet.net/prod.php?which=57895

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Anarchy.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
