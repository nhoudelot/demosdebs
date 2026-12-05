% lisa-by-eclipse(6) Lisa | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-04

# NOM
lisa-by-eclipse - lance la démo MS-DOS Lisa d'Eclipse dans DOSBox-X

# SYNOPSIS
**lisa-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Lisa** est une démo pour MS-DOS réalisée par le groupe français
Eclipse, 1re de la compétition de démos PC de la Gasp 1995. Elle est
dédiée à toutes les femmes qui comprennent la passion des démos. Elle
demande une carte Super VGA, et une Gravis UltraSound ou une Sound
Blaster pour la musique.

Code : Light Show. Graphismes : Profil, Zany Bird. Musique : Rez.

**lisa-by-eclipse** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de la démo.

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
    **LISA** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/lisa-by-eclipse/LISA.EXE.init*
:   L'exécutable MS-DOS de la démo. Il s'ouvre lui-même en
    lecture-écriture : le lanceur en place une copie modifiable, nommée
    LISA.EXE, dans un dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/lisa-by-eclipse*, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/lisa-by-eclipse/lisa-by-eclipse.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/lisa-by-eclipse/LISA.DOC*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=210

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Eclipse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
