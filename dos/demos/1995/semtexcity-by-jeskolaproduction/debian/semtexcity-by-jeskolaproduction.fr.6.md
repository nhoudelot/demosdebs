% semtexcity-by-jeskolaproduction(6) Semtex City | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jeskola! Productions
% 2026-12-04

# NOM
semtexcity-by-jeskolaproduction - lance la démo MS-DOS Semtex City de Jeskola! Productions dans DOSBox-X

# SYNOPSIS
**semtexcity-by-jeskolaproduction** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Semtex City** est une démo pour MS-DOS réalisée par le groupe
finlandais Jeskola! Productions la nuit précédant la Juhla 1995, où elle
a fini 1re de la compétition de démos PC. La musique demande une Gravis
UltraSound avec au moins 512 Ko.

Code et musique : Taika-Jim. Graphismes : Kowtow, Jate. Logo
vectoriel : Reward / Complex.

**semtexcity-by-jeskolaproduction** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée et la vitesse du processeur au maximum.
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
    **SEMTEX** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/semtexcity-by-jeskolaproduction/SEMTEX.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/semtexcity-by-jeskolaproduction/SEMTEX.MOD.init*
:   La musique de la démo. La démo l'ouvre en lecture-écriture : le
    lanceur en place une copie modifiable, nommée SEMTEX.MOD, dans un
    dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/semtexcity-by-jeskolaproduction*, supprimé à la
    fermeture de DOSBox-X.

*/usr/share/semtexcity-by-jeskolaproduction/semtexcity-by-jeskolaproduction.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/semtexcity-by-jeskolaproduction/SEMTEX.TXT*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=4741

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Jeskola! Productions.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
