% bomb-by-dentifrice(6) Bomberman Attitude | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dentifrice
% 2026-12-03

# NOM
bomb-by-dentifrice - lance l'intro MS-DOS Bomberman Attitude de Dentifrice dans DOSBox-X

# SYNOPSIS
**bomb-by-dentifrice** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Bomberman Attitude** est une intro 64k pour MS-DOS réalisée par le
groupe français Dentifrice. Une préversion a été présentée à la Saturne
Party 1996, où elle a fini 5e de la compétition d'intros PC ; le paquet
contient la version finale. La musique est jouée sur une Gravis
UltraSound.

Code : Remdy, Kezax. Graphismes : NTSC. Graphismes supplémentaires :
Easy, Exocet/JFF. Musique : JD/Implant. Système sonore : Mikmak.

**bomb-by-dentifrice** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X monte
comme lecteur X: un dossier de travail propre à l'utilisateur, où
l'intro peut écrire son fichier REMDYSUX.TMP. DOSBox-X se ferme à la fin
de l'intro.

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
    **DEN-BOMB** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/bomb-by-dentifrice/DEN-BOMB.EXE*
:   L'exécutable MS-DOS de l'intro.

*$XDG_RUNTIME_DIR/bomb-by-dentifrice/*
:   Le dossier de travail de l'utilisateur monté comme lecteur X:, avec
    des liens vers les fichiers de l'intro et le fichier REMDYSUX.TMP
    écrit par l'intro, supprimé à la fermeture de DOSBox-X.

*/usr/share/bomb-by-dentifrice/bomb-by-dentifrice.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/bomb-by-dentifrice/DEN-BOMB.TXT*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=1126

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Dentifrice.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
