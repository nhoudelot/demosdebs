% iwgiwrm-by-dentifrice(6) If I was a Girl, I would rape myself | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dentifrice
% 2026-12-03

# NOM
iwgiwrm-by-dentifrice - lance l'intro MS-DOS If I was a Girl, I would rape myself de Dentifrice dans DOSBox-X

# SYNOPSIS
**iwgiwrm-by-dentifrice** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**If I was a Girl, I would rape myself** est une intro 64k pour MS-DOS
réalisée par le groupe français Dentifrice pour la Volcanic Party 2 en
mars 1996, où elle a fini 3e de la compétition d'intros combinée. Elle
est écrite en assembleur et joue sa musique sur une Gravis UltraSound.

Code : Remdy. Graphismes : NTSC, Easy. Musique GUS : Gandbox. Système
sonore : Mikmak.

**iwgiwrm-by-dentifrice** lance l'intro dans DOSBox-X, avec une Gravis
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
    **DEN-GIRL** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/iwgiwrm-by-dentifrice/DEN-GIRL.EXE*
:   L'exécutable MS-DOS de l'intro.

*$XDG_RUNTIME_DIR/iwgiwrm-by-dentifrice/*
:   Le dossier de travail de l'utilisateur monté comme lecteur X:, avec
    des liens vers les fichiers de l'intro et le fichier REMDYSUX.TMP
    écrit par l'intro, supprimé à la fermeture de DOSBox-X.

*/usr/share/iwgiwrm-by-dentifrice/iwgiwrm-by-dentifrice.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/iwgiwrm-by-dentifrice/DEN-GIRL.TXT.gz*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=905

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Dentifrice.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
