% lemuseum-by-jff(6) Le Museum | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Just For Fun
% 2026-12-04

# NOM
lemuseum-by-jff - lance l'intro MS-DOS Le Museum de Just For Fun dans DOSBox-X

# SYNOPSIS
**lemuseum-by-jff** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Le Museum** est une intro 64k pour MS-DOS réalisée par le groupe
français Just For Fun (JFF). Elle a été codée en deux jours à la
Slach 3, à La Teste de Buch, en juillet 2001, où elle a fini 4e.

Code : Cleaner. Graphismes : Exocet. Musique : Benji.

L'archive contient deux versions. **MUSE-GUS.EXE** est la version de la
party, pour la Gravis UltraSound seulement. **JFF-MUSE.EXE** est la
version finale de décembre 2001, qui gère la Gravis UltraSound et les
cartes Sound Blaster, avec quelques optimisations de vitesse.

**lemuseum-by-jff** lance la version de la party dans DOSBox-X, avec une
Gravis UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. L'intro demande d'abord le port de la carte : le lanceur répond
**4** (240h) avec la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se
ferme à la fin de l'intro.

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
    **MUSE-GUS** pour lancer la version de la party, puis **4** à la
    question du port, ou **JFF-MUSE** pour lancer la version finale.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/lemuseum-by-jff/MUSE-GUS.EXE*
:   L'exécutable MS-DOS de la version de la party.

*/usr/share/lemuseum-by-jff/JFF-MUSE.EXE.init*
:   L'exécutable MS-DOS de la version finale, copié dans
    *$XDG_RUNTIME_DIR/lemuseum-by-jff/JFF-MUSE.EXE* au lancement, car il
    s'ouvre lui-même en lecture-écriture.

*$XDG_RUNTIME_DIR/lemuseum-by-jff/*
:   Le dossier de travail de l'utilisateur, monté comme lecteur X:, avec
    des liens vers les fichiers de l'intro, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/lemuseum-by-jff/lemuseum-by-jff.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/lemuseum-by-jff/JFF-MUSE.NFO*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=3254

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Just For Fun.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
