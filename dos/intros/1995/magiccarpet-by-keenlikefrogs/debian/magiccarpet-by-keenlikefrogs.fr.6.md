% magiccarpet-by-keenlikefrogs(6) Magic Carpet | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Keen Like Frogs
% 2026-12-03

# NOM
magiccarpet-by-keenlikefrogs - lance l'intro MS-DOS Magic Carpet de Keen Like Frogs dans DOSBox-X

# SYNOPSIS
**magiccarpet-by-keenlikefrogs** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Magic Carpet** est une intro 64k pour MS-DOS publiée par le groupe
allemand Keen Like Frogs (K.L.F.) en novembre 1995. Cette version de
party a fini 1re de la compétition d'intros 64k PC de la Wired 1995.

Code : Hotblack, avec r0k. Musique : r0k.

**magiccarpet-by-keenlikefrogs** lance l'intro dans DOSBox-X, avec une
Gravis UltraSound émulée et la vitesse du processeur réglée à 15000
cycles. DOSBox-X se ferme à la fin de l'intro.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/magiccarpet-by-keenlikefrogs/MAGIC64.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/magiccarpet-by-keenlikefrogs/magiccarpet-by-keenlikefrogs.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/magiccarpet-by-keenlikefrogs/*
:   Le dossier de travail de l'utilisateur monté comme lecteur X:, avec
    des liens vers les fichiers de l'intro, supprimé à la fermeture de
    DOSBox-X.

*$XDG_RUNTIME_DIR/magiccarpet-by-keenlikefrogs/\_\_\_KLF\_\_.EXE*
:   Le programme extrait par l'intro à son lancement.

*/usr/share/doc/magiccarpet-by-keenlikefrogs/64KARPET.DOC*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=1525

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Keen Like Frogs.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
