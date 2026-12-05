% explicit-by-hornet-otm(6) Explicit | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hornet & OTM
% 2026-12-05

# NOM
explicit-by-hornet-otm - lance la démo MS-DOS Explicit de Hornet & OTM dans DOSBox-X

# SYNOPSIS
**explicit-by-hornet-otm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Explicit** est une démo pour MS-DOS réalisée par les groupes
nord-américains Hornet et OTM, publiée le 2 juin 1996 (version 0.97,
version de compétition) pour la NAID 1996, où elle a fini 3e de la
compétition de démos. Elle est écrite en Borland Pascal 7 et tourne en
mode protégé 16 bits. Sa musique demande une Gravis UltraSound.

Code : Trixter. Graphismes : Stony.

**explicit-by-hornet-otm** copie les fichiers de la démo dans un
dossier de travail de l'utilisateur (la démo les ouvre en lecture et
écriture), puis la lance dans DOSBox-X, avec une Gravis UltraSound
émulée sur le port 240h et la vitesse du processeur au maximum. La démo
demande d'abord la carte son, son port, son IRQ et son DMA : le lanceur
répond **9** (Gravis UltraSound) puis Entrée pour les valeurs par
défaut, avec la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à
la fin de la démo.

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
    **EXPLICIT** pour la lancer, puis **9** et Entrée aux questions sur
    la carte son.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/explicit-by-hornet-otm/EXPLICIT.EXE*
:   L'exécutable MS-DOS de la démo, avec le gestionnaire d'exécution
    Borland RTM.000 et DPMI16BI.000.

*/usr/share/explicit-by-hornet-otm/*
:   Les données et la musique de la démo.

*/usr/share/explicit-by-hornet-otm/explicit-by-hornet-otm.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/explicit-by-hornet-otm/*
:   Le dossier de travail de la démo, supprimé à la fermeture de DOSBox-X.

# INFOS
https://www.pouet.net/prod.php?which=2500

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Hornet & OTM.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
