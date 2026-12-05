% goldorak-by-realtime(6) Goldorak | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Realtime
% 2026-12-04

# NOM
goldorak-by-realtime - lance la démo MS-DOS Goldorak de Realtime dans DOSBox-X

# SYNOPSIS
**goldorak-by-realtime** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Goldorak** est une démo pour MS-DOS réalisée par le groupe français
Realtime, publiée le 23 juin 1995, qui a fini 1re de la compétition de
démos PC de la Somewhere in Holland 1995. Ses quatre parties
(introduction, décollage, combat, fin) racontent l'histoire du robot
Goldorak. La musique demande une Gravis UltraSound.

Code, graphismes et système sonore : Mythos et Scarfman. Musique : The
Tac-Tac Family (TOF et Vlad), Mythos, Scarfman.

**goldorak-by-realtime** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. Pendant la
démo, **Entrée** passe à la partie suivante et **Échap** quitte.
DOSBox-X se ferme à la fin de la démo.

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
    **GOLDORAK** pour la lancer, ou **GOLDORAK** suivi d'un nombre de 1
    à 4 pour commencer à cette partie.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/goldorak-by-realtime/GOLDORAK.EXE.init*
:   L'exécutable MS-DOS de la démo. Il s'ouvre lui-même en
    lecture-écriture : le lanceur en place une copie modifiable, nommée
    GOLDORAK.EXE, dans un dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/goldorak-by-realtime*, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/goldorak-by-realtime/goldorak-by-realtime.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/goldorak-by-realtime/GOLDORAK.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=3404

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Realtime.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
