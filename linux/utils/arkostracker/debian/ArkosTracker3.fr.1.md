% ArkosTracker3(1) Version 3.7 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Julien Névo
% 2026-11-21

# NOM

**ArkosTracker3** - tracker musical pour le soundchip AY-3-8912/YM2149

# SYNOPSIS

**ArkosTracker3** [*morceau*]

**ArkosTracker3** **-h**|**\-\-help**

# DESCRIPTION

**Arkos Tracker** est un tracker musical pour les ordinateurs rétro qui
partagent le soundchip AY-3-8912/YM2149 : Amstrad CPC et PCW, ZX Spectrum,
Pentagon, SpecNext, MSX, SVI, Atari ST/XE/XL, Oric, Apple II, Vectrex et
Sharp MZ-700. Il gère plusieurs PSG, les enveloppes matérielles, les
digidrums, les samples, les tables d'arpèges et de pitch, et les effets
sonores.

Les morceaux Arkos Tracker 3 (*.aks*) sont chargés et enregistrés, et les
morceaux d'Arkos Tracker 1 et 2, STarKos, SoundTrakker 128, Chip'n'Sfx,
Vortex Tracker II, WYZ Tracker, Furnace, ainsi que les fichiers MOD et MIDI,
peuvent être importés.

Les morceaux peuvent être exportés pour le matériel d'origine (AKG, AKM,
AKY, FAP, RAW, événements, effets sonores), avec les players fournis dans
*/usr/share/arkostracker/hardware/*, ou en fichiers WAV, YM et VGM. Les
mêmes exports sont disponibles en ligne de commande, voir
**arkostracker-tools**(1).

# OPTIONS

*morceau*
:   Chemin d'un morceau à charger au démarrage. Tous les formats importables
    sont acceptés.

**-h**, **\-\-help**
:   Affiche l'utilisation et quitte.

# FICHIERS

*/usr/share/arkostracker/songs/*
:   Morceaux d'exemple.

*/usr/share/arkostracker/instruments/*
:   Instruments d'exemple.

*/usr/share/arkostracker/hardware/*
:   Sources des players (Z80, 6502 et 68000) et de leurs testeurs.

*/usr/share/arkostracker/tips/*
:   Astuces affichées sur l'écran d'accueil.

*$XDG_CONFIG_HOME/arkostracker/ArkosTracker3.properties*
:   Préférences (*~/.config/arkostracker/* par défaut). Au premier
    lancement, un fichier *~/.ArkosTracker3/ArkosTracker3.properties* créé
    par la version amont y est copié.

*~/.config/ArkosTracker3/crashlog.txt*
:   Rapport écrit si le programme plante.

# BOGUES

Signalez les bogues du programme à l'auteur, voir
<https://www.julien-nevo.com/arkostracker/>. Signalez les problèmes du
paquet Debian à son mainteneur.

# VOIR AUSSI

**arkostracker-tools**(1)

Le manuel en ligne : <https://www.julien-nevo.com/arkostracker/>

# AUTEURS

Arkos Tracker est écrit par Julien Névo (Targhan/Arkos). Le player FAP est
de Hicks/Vanity et Gozeur/Contrast, le player AKY 68000 de ggn, le player
Apple II/Oric d'Arnaud Cocquière et le player Atari XE/XL de Krzysztof
Dudek.

Cette page de manuel a été écrite pour le paquet Debian.

# COPYRIGHT

Arkos Tracker is released under the MIT license. It uses the JUCE library
under the terms of the GNU General Public License version 3.
