% reicast(6) Version 20.04 | Manuel utilisateur de reicast
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,reicast team
% 2026-11-28

# NOM
**reicast** - émulateur de la Sega Dreamcast

# SYNOPSIS
**reicast** [*OPTIONS*]... [*FICHIER IMAGE*]

# DESCRIPTION
**reicast** est un émulateur multi-plateforme de la Sega Dreamcast.

Sans option, reicast lit tous ses réglages dans le fichier de configuration :

    reicast

Pour charger une image précise à la place de celle du fichier de
configuration :

    reicast /chemin/vers/votre/image.gdi

Pour lancer reicast sous X11 en plein écran :

    reicast -config x11:fullscreen=1

# OPTIONS
**-config** *section***:***option***=***valeur*
:   Remplace temporairement une valeur du fichier de configuration.

*FICHIER IMAGE*
:   Charge une image précise. reicast accepte les images GDI, CHDv4 et CDI,
    mais il vaut mieux éviter les images CDI, qui posent souvent problème. Sans
    image en ligne de commande, reicast utilise l'option **image** de la
    section **config** du fichier de configuration.

# FICHIER DE CONFIGURATION
*~/.config/reicast/emu.cfg*

# SAUVEGARDES DE LA VMU
Les sauvegardes de la VMU se trouvent dans *~/.local/share/reicast/*. Par
défaut, reicast crée deux fichiers VMU pour la première manette :
*vmu_save_A1.bin* et *vmu_save_A2.bin*.

# BIOS ET ROM FLASH
reicast a besoin des ROM du BIOS et de la mémoire flash d'une vraie
Dreamcast. Pour des raisons de droit d'auteur, elles ne peuvent pas être
fournies avec reicast : il faut les extraire de votre propre Dreamcast.
reicast les cherche dans :

    ~/.local/share/reicast/data/dc_boot.bin
    ~/.local/share/reicast/data/dc_flash.bin

Sans ces fichiers, reicast utilise reios, un remplaçant expérimental du BIOS
de la Dreamcast. Il est moins stable et certaines fonctions manquent (par
exemple, le démarrage sur le menu de la Dreamcast ne fonctionne pas).

# COMMANDES
reicast lit les entrées par les périphériques d'événements du noyau (evdev).
Le numéro du périphérique se règle dans le fichier de configuration :

    [input]
    evdev_device_id_1 = X
    evdev_mapping_1 = ma_correspondance.cfg

Vous pouvez créer vos propres correspondances avec **reicast-joyconfig**(6).
Placez-les dans le dossier *mappings* du dossier de reicast
(*~/.local/share/reicast*), ou indiquez un chemin absolu (qui commence par
« / »).

Sans fichier de correspondance, reicast cherche un fichier portant le nom du
périphérique dans votre dossier *mappings* (par exemple « Logitech RumblePad 2
USB.cfg »), ou utilise une des correspondances fournies (par exemple pour les
manettes Xbox 360).

Si l'entrée evdev fonctionne, il vaut mieux désactiver l'ancienne API des
joysticks :

    [input]
    joystick_device_id = -1

Si votre version de reicast est compilée pour X11, désactivez la gestion du
clavier X11 si votre manette est détectée comme un clavier :

    [input]
    enable_x11_keyboard = -1

# AUTEURS
reicast est développé par de nombreuses personnes, listées sur
<https://github.com/reicast/reicast-emulator/graphs/contributors>.

C'est un logiciel libre, distribué sous les termes de la licence publique
générale GNU (version 2).

Cette page de manuel a été traduite par Claude Opus 5.5
<noreply@anthropic.com> d'après la page de manuel amont, pour le paquet
Debian, et relue par Nicolas HOUDELOT <nicolas@demosdebs.org>.

# VOIR AUSSI
**reicast-joyconfig**(6)
