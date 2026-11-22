% hxcfloppyemulator(1) Version 2.17.1.1 | Commandes utilisateur
% Jean-François DEL NERO; Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5
% 2026-11-22

# NOM

hxcfloppyemulator - convertisseur graphique d'images de disquettes et serveur USB HxC Floppy Emulator

# SYNOPSIS

**hxcfloppyemulator** [_image_]

# DESCRIPTION

**HxCFloppyEmulator** est le logiciel graphique (construit avec FLTK) qui
accompagne le matériel HxC Floppy Emulator (versions USB et carte SD).

Il charge, analyse et convertit des images de disquettes dans de nombreux
formats (HFE, ADF, IMG, DSK, IPF, SCP, flux KryoFlux et bien d'autres),
affiche les pistes et les secteurs d'un disque, parcourt et construit des
disques DOS/FAT et AmigaDOS, convertit des dossiers entiers par lot, crée le
fichier de configuration du SD HxC Floppy Emulator, et pilote un USB HxC
Floppy Emulator comme serveur d'images de disquettes.

Les images peuvent aussi être chargées par glisser-déposer sur la fenêtre
principale. Utilisez l'outil en ligne de commande **hxcfe**(1) pour lister
tous les formats pris en charge.

# OPTIONS

_image_
:   Image de disquette ou fichier de flux à charger au démarrage.

**hxcfloppyemulator** n'a pas d'autre option en ligne de commande : tout se
fait dans son interface graphique.

# FICHIERS

*$XDG_STATE_HOME/hxcfloppyemulator/laststate.script*
:   État de l'interface (dossiers source et destination et format cible
    du convertisseur par lot), enregistré par le programme. Par défaut :
    *~/.local/state/hxcfloppyemulator/laststate.script*. Un
    *laststate.script* dans le dossier courant, l'emplacement utilisé avant
    que le paquet Debian suive la spécification XDG, est encore lu en
    premier.

*$XDG_CONFIG_HOME/hxcfloppyemulator/config.script*
:   Script libhxcfe facultatif exécuté au démarrage, après le fichier d'état
    du dossier courant (par défaut : *~/.config/hxcfloppyemulator/*). Il
    contient des commandes **set** _VARIABLE_ _valeur_. Un *config.script*
    dans le dossier courant est aussi lu.

# BOGUES

Signalez les bogues sur <https://github.com/jfdelnero/HxCFloppyEmulator/issues>.

# VOIR AUSSI

**hxcfe**(1)

Site du projet : <https://hxc2001.com>

# AUTEURS

HxCFloppyEmulator est écrit par Jean-François DEL NERO <hxc2001@hxc2001.com>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (C) 2006-2026 Jean-François DEL NERO / HxC2001.
License GPLv2+: GNU GPL version 2 or later <https://www.gnu.org/licenses/gpl-2.0.html>.
