% magicbiniou-by-eclipse(6) Magic Biniou | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-05

# NOM
magicbiniou-by-eclipse - lance la démo MS-DOS Magic Biniou d'Eclipse dans DOSBox-X

# SYNOPSIS
**magicbiniou-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Magic Biniou** est une démo pour MS-DOS réalisée par le groupe
français Eclipse pour la Volcanic Party 2, en mars 1996, où elle a
gagné la compétition de démos combinée. Voici la version 1.01 de juin
1996, qui corrige la gestion de la Gravis UltraSound. Elle tourne sur
EOS 2.07, l'extendeur DOS d'Eclipse.

Musique : Rez. Eclipse réunissait alors Hacker Croll et Light Show
(code), Zany Bird et Profil (graphismes), et Rez (musique).

**magicbiniou-by-eclipse** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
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
    **MAGIC** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/magicbiniou-by-eclipse/MAGIC.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/magicbiniou-by-eclipse/magicbiniou-by-eclipse.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/magicbiniou-by-eclipse/MAGIC.DOC*, */usr/share/doc/magicbiniou-by-eclipse/ECLIPSE.NFO*
:   Les textes publiés avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=209

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Eclipse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
