% phenotype-by-purge(6) Phenotype | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Purge
% 2026-12-04

# NOM
phenotype-by-purge - lance la démo MS-DOS Phenotype de Purge dans DOSBox-X

# SYNOPSIS
**phenotype-by-purge** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Phenotype** est une démo de codeurs pour MS-DOS réalisée en trois
semaines par le groupe allemand Purge, 3e de la compétition de démos PC
de la Wired 1995. C'est la version corrigée du 27 décembre 1995. La
musique, un module DMF, est jouée sur la Gravis UltraSound ou la Sound
Blaster.

Code : Hoodoo, HSMF. Musique : Faun. Graphismes : The Räd-Äd.

**phenotype-by-purge** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h, IRQ 5, DMA 3 et la vitesse d'un
i486DX2-66. La démo affiche d'abord un menu de configuration du son : le
lanceur garde Gravis Ultrasound, choisit le port 240h, l'IRQ 5 et le
DMA 3, puis lance la démo, avec la commande **AUTOTYPE** de DOSBox-X.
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
    **PHENOTYP** pour la lancer, puis dans le menu (flèches) gardez
    Gravis Ultrasound, choisissez le port 240h, l'IRQ 5 et le DMA 3, et
    appuyez sur **Entrée**.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/phenotype-by-purge/PHENOTYP.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/phenotype-by-purge/PHENOTYP.PUR*
:   Les données de la démo.

*/usr/share/phenotype-by-purge/HER.DMF.init*
:   La musique de la démo. La démo l'ouvre en lecture-écriture : le
    lanceur en place une copie modifiable, nommée HER.DMF, dans un
    dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/phenotype-by-purge*, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/phenotype-by-purge/phenotype-by-purge.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/phenotype-by-purge/PHENOTYP.INF*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=1522

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Purge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
