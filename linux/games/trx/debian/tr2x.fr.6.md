% tr2x(6) Version 1.0.3 | Manuel utilisateur de TR2X
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-28

# NOM
**tr2x** - réimplémentation libre de Tomb Raider II

# SYNOPSIS
**tr2x** [*options*]

# DESCRIPTION
**TR2X** est une réimplémentation libre de *Tomb Raider II* (1997), réalisée
par LostArtefacts avec le moteur TRX. Elle corrige de nombreux bogues du jeu
original et ajoute un rendu moderne, l'écran large et les hautes résolutions,
des graphismes améliorés et de nombreuses options, réglables dans le jeu ou
dans le fichier de configuration.

Les données du jeu original sont nécessaires (CD-ROM PC de Tomb Raider II) :
copiez les niveaux *.tr2* et les autres fichiers dans
*/usr/share/games/tr2x/data/*, la musique dans */usr/share/games/tr2x/music/*
et les vidéos dans */usr/share/games/tr2x/fmv/*, ou dans les mêmes dossiers
sous *~/.local/share/games/tr2x/*. Voir */usr/share/doc/tr2x/README.Debian*.

# OPTIONS
**-g**, **\--gold**
:   Lance l'extension The Golden Mask.

**-l**, **\--level** *chemin*
:   Lance un fichier de niveau précis.

**-s**, **\--save** *num*
:   Charge la sauvegarde de l'emplacement *num* (à partir de 1).

**-q**, **\--quiet**
:   N'affiche que les erreurs dans le journal.

**\--test-record** *chemin*, **\--test-replay** *chemin*
:   Enregistre les actions de jeu dans un fichier, ou les rejoue.

**\--headless**, **\--headless-fps** *ips*
:   Rejoue sans afficher de fenêtre, à la fréquence d'images indiquée.

**\--debug-render-performance**
:   Affiche des informations de diagnostic après chaque image.

**-h**, **\--help**
:   Affiche les options disponibles et quitte.

# FICHIERS
*/usr/lib/\<multiarch\>/tr2x/*
:   l'exécutable, avec des liens vers les données de */usr/share/games/tr2x/*.

*/usr/share/games/tr2x/*
:   les fichiers libres de TR2X (configuration, déroulement du jeu, shaders,
    scripts) et les données du jeu original copiées par l'administrateur.

*$XDG_DATA_HOME/games/tr2x/*
:   les fichiers de l'utilisateur (par défaut *~/.local/share/games/tr2x/*) :
    la configuration *cfg/TR2X.json5*, l'historique de la console, les
    sauvegardes dans *saves/*, les captures dans *screenshots/* et le journal
    *TRX.log*. Les données de jeu placées ici sont lues avant celles du
    système. La configuration des anciens paquets (*~/.config/tr2x/*) y est
    copiée au premier lancement.

# BOGUES
Aucun bogue connu. Les données du jeu original ne sont pas fournies.

# VOIR AUSSI
**tr1x**(6)

Page du projet : <https://github.com/LostArtefacts/TRX>

# AUTEURS
TR2X est développé par LostArtefacts.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
