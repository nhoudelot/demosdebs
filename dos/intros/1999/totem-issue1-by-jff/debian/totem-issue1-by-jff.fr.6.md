% totem-issue1-by-jff(6) Totem issue #1 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Just For Fun
% 2026-12-04

# NOM
totem-issue1-by-jff - lance le diskmag MS-DOS Totem issue #1 de Just For Fun dans DOSBox-X

# SYNOPSIS
**totem-issue1-by-jff** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Totem issue #1** est « the weird chartsmag by JFF » : un diskmag pour
MS-DOS réalisé par le groupe français Just For Fun, sorti en juillet
1999, avec les résultats d'un vote de la scène (meilleurs groupes,
codeurs, graphistes, musiciens, démos, intros 64k, parties… et les
pires). Ce fut le premier et dernier numéro de Totem.

Code : Cleaner. Graphismes : Exocet, Bat (logo de l'intro et lapin).
Musique : Benji. Dépouillement des votes : Benji et Exocet.
Bibliothèque VESA : Revelation VBE de Babyloon/Revelation. Système
sonore : USMP de FreddyV/Useless.

**totem-issue1-by-jff** lance le diskmag dans DOSBox-X, avec une Sound
Blaster 16 et une Gravis UltraSound émulées, et la vitesse du
processeur au maximum. Utilisez la souris pour le lire.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance le diskmag dans une fenêtre.

**\-\-fullscreen**
:   Lance le diskmag en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur du diskmag, sans le lancer. Tapez
    **TOTEM** pour le lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/totem-issue1-by-jff/TOTEM.EXE.init*
:   L'exécutable MS-DOS du diskmag, copié dans le dossier de travail
    sous le nom TOTEM.EXE, car le diskmag l'ouvre en lecture-écriture.

*/usr/share/totem-issue1-by-jff/totem-issue1-by-jff.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/totem-issue1-by-jff/*
:   Le dossier de travail de l'utilisateur, monté comme lecteur X:, avec
    la copie de TOTEM.EXE, supprimé à la fermeture de DOSBox-X.

*/usr/share/doc/totem-issue1-by-jff/TOTEM.NFO*
:   Le texte publié avec le diskmag.

*/usr/share/doc/totem-issue1-by-jff/HEROIN#2.VOT*
:   Le bulletin de vote du diskmag Heroin #2 de Beyond, diffusé avec
    Totem.

# INFOS
https://www.pouet.net/prod.php?which=1480

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
Le diskmag a été réalisé par Just For Fun.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
