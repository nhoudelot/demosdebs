% shipwright(6) Version 9.3.1 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,HarbourMasters
% 2026-11-29

# NOM

shipwright - Ship of Harkinian, un portage PC de The Legend of Zelda: Ocarina of Time

# SYNOPSIS

**shipwright**

# DESCRIPTION

Ship of Harkinian (SoH) est un portage PC natif de *The Legend of Zelda:
Ocarina of Time*, réalisé par HarbourMasters à partir de la décompilation
du jeu. Il ajoute les hautes résolutions et l'écran large, la prise en
charge des manettes modernes, les packs de textures et les mods, de
nombreuses améliorations et un randomizer.

Le paquet ne contient aucune donnée du jeu. Au premier lancement, si
aucun fichier **oot.o2r** ou **oot-mq.o2r** n'est trouvé, le jeu propose
d'en créer un : choisissez une ROM d'Ocarina of Time (ou de Master Quest)
dans la boîte de dialogue, et ses données sont extraites dans le dossier
des données. Les archives créées par une version plus ancienne du jeu
sont supprimées puis extraites à nouveau. Les ROM prises en charge sont listées dans
*/usr/share/doc/shipwright/supportedHashes.json*. La boîte de dialogue
demande **zenity**(1) ou **kdialog**(1).

# OPTIONS

**shipwright** n'a aucune option en ligne de commande. Tous les réglages
se font dans le menu du jeu.

# TOUCHES

**F1**
:   Affiche ou masque la barre de menu.

**F11**
:   Bascule entre le plein écran et la fenêtre.

# ENVIRONNEMENT

**SHIP_HOME**
:   Dossier utilisé à la place de *$XDG_DATA_HOME/shipwright* pour les
    données de l'utilisateur (voir FICHIERS).

**XDG_DATA_HOME**
:   Dossier de base des données de l'utilisateur, *~/.local/share* s'il
    n'est pas défini.

# FICHIERS

*$XDG_DATA_HOME/shipwright/oot.o2r*, *$XDG_DATA_HOME/shipwright/oot-mq.o2r*
:   Données du jeu extraites de la ROM.

*$XDG_DATA_HOME/shipwright/shipofharkinian.json*, *$XDG_DATA_HOME/shipwright/imgui.ini*
:   Réglages.

*$XDG_DATA_HOME/shipwright/Save/*
:   Parties sauvegardées.

*$XDG_DATA_HOME/shipwright/mods/*
:   Mods et packs de textures (fichiers *.o2r*, *.zip* ou *.otr*), chargés
    au démarrage.

*$XDG_DATA_HOME/shipwright/logs/*
:   Journaux.

*/usr/share/games/shipwright/*
:   **soh.o2r** (données propres au portage) et, dans *assets/*, la
    description des données à extraire de chaque ROM prise en charge.

# BOGUES

Signalez les bogues sur <https://github.com/HarbourMasters/Shipwright/issues>.

# VOIR AUSSI

*/usr/share/doc/shipwright/README.Debian*

# AUTEURS

Ship of Harkinian est développé par HarbourMasters.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
