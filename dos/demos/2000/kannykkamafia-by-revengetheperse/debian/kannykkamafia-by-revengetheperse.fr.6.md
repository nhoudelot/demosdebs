% kannykkamafia-by-revengetheperse(6) kännykkä mafia | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Revenge The Perse
% 2026-12-05

# NOM
kannykkamafia-by-revengetheperse - lance la démo MS-DOS kännykkä mafia de Revenge The Perse dans DOSBox-X

# SYNOPSIS
**kannykkamafia-by-revengetheperse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**kännykkä mafia** (« la mafia du téléphone portable ») est une démo
pour MS-DOS réalisée par le groupe finlandais Revenge The Perse (RTP),
classée 10e dans la compétition de démos PC d'Elevator 2000. La musique
est jouée par MIDAS sur une Gravis UltraSound ou une Sound Blaster.

Code et graphismes : Jans-peter. Musique : Dalai laama.

**kannykkamafia-by-revengetheperse** lance la démo dans DOSBox-X, avec
une Gravis UltraSound émulée et la vitesse du processeur au maximum.
Après le chargement de la musique et des graphismes, la démo attend une
touche (« All done - hit anykey ») : le lanceur y répond par Entrée.
DOSBox-X se ferme à la fin de la démo, après environ deux minutes.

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
    **MAFIA** pour la lancer, puis appuyez sur une touche après le
    chargement.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/kannykkamafia-by-revengetheperse/MAFIA.EXE*, */usr/share/kannykkamafia-by-revengetheperse/CWSDPMI.EXE*
:   L'exécutable MS-DOS de la démo (DJGPP) et son hôte DPMI.

*/usr/share/kannykkamafia-by-revengetheperse/MAFIA.DAT*
:   Les données de la démo.

*/usr/share/kannykkamafia-by-revengetheperse/kannykkamafia-by-revengetheperse.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/kannykkamafia-by-revengetheperse*
:   Le dossier de travail propre à l'utilisateur, avec des liens vers
    les fichiers de la démo, monté par DOSBox-X : la démo y écrit sa
    musique dans TEMP.XM. Il est supprimé à la fermeture de DOSBox-X.

# INFOS
https://www.pouet.net/prod.php?which=4727

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Revenge The Perse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
