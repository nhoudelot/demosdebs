% cap32(6) Version 4.6.0 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Colin Pitrat
% 2026-11-21

## NOM

**cap32** - Caprice32, émulateur Amstrad CPC

## SYNOPSIS

**cap32** [*OPTION*]... [*FICHIER*]...

## DESCRIPTION

**Caprice32** est un émulateur des ordinateurs familiaux 8 bits Amstrad CPC.
Il émule les modèles CPC464, CPC664 et CPC6128, et partiellement la gamme Plus
(464+, 6128+, GX4000).

### Chargement des médias

Les *FICHIER*s passés en arguments sont insérés dans les emplacements de la
machine émulée. L'emplacement est choisi d'après l'extension du fichier :

**.dsk**, **.ipf**, **.raw**
:   image de disquette (DSK, Interchangeable Preservation Format, CT-RAW). La
    première image va dans le lecteur A, la deuxième dans le lecteur B.

**.cdt**, **.voc**
:   image de cassette.

**.cpr**
:   image de cartouche (gamme Plus).

**.sna**
:   instantané (snapshot).

**.zip**
:   archive zip contenant l'un des fichiers ci-dessus.

Les entrées **cart_path**, **snap_path**, **dsk_path** et **tape_path** du
fichier de configuration ne fixent que le dossier ouvert par le sélecteur de
fichiers de l'interface. Les fichiers passés en ligne de commande doivent être
donnés avec leur chemin complet.

### Touches

Les fonctions de l'émulateur utilisent les touches de fonction de l'hôte. Les
touches de fonction du CPC sont émulées par le pavé numérique ; sans pavé
numérique, elles sont accessibles depuis le clavier virtuel.

**F1**
:   afficher le menu (et mettre l'émulateur en pause)

**F2**
:   basculer entre plein écran et fenêtre

**F3**
:   faire une capture d'écran

**F4**
:   appuyer sur la touche lecture du lecteur de cassettes

**F5**
:   réinitialiser l'émulateur

**F6**
:   arrêt Multiface II (utilisateurs avancés)

**F7**
:   activer ou désactiver l'émulation du joystick

**F8**
:   afficher ou masquer le nombre d'images par seconde

**F9**
:   activer ou désactiver la limitation de vitesse

**F10**
:   quitter l'émulateur

**F12**
:   activer ou désactiver le mode débogage

**Maj+F1**
:   afficher le clavier virtuel

**Maj+F3**
:   faire un instantané de la machine

Ces associations se modifient dans le fichier de correspondance du clavier de
l'hôte.

### Joystick

Quand l'émulation du joystick est active (**F7**), les vrais joysticks sont
désactivés, et les flèches ainsi que les touches **X** et **Z** (boutons de
tir) émulent le premier joystick du CPC. Les entrées
**joystick_menu_button** et **joystick_vkeyboard_button** de la configuration
associent le menu et le clavier virtuel à des boutons d'un vrai joystick, pour
utiliser l'émulateur uniquement au joystick.

### Disposition du clavier

La disposition du clavier du CPC est fixée par l'entrée **keyboard** de la
configuration (0 : anglais, 1 : français, 2 : espagnol). Le fichier de
correspondance du clavier de l'hôte est fixé par l'entrée **kbd_layout** et
cherché dans le dossier **resources_path**
(*/usr/share/caprice32/resources*). Des fichiers sont fournis pour les claviers
américain, britannique, français, allemand et espagnol.

## OPTIONS

**-a**, **\-\-autocmd**=*COMMANDE*
:   taper *COMMANDE* au clavier du CPC dès que l'émulateur a démarré.
    L'option peut être répétée, chaque commande est suivie d'un retour à la
    ligne. Exemple : **cap32 -a 'print "Hello"' -a 'print "World"'**

**-c**, **\-\-cfg_file**=*FICHIER*
:   utiliser *FICHIER* comme fichier de configuration à la place de celui par
    défaut.

**-h**, **\-\-help**
:   afficher une aide courte et quitter.

**-i**, **\-\-inject**=*FICHIER*
:   charger le binaire *FICHIER* en mémoire une fois le CPC démarré.

**-o**, **\-\-offset**=*ADRESSE*
:   adresse de chargement du binaire donné avec **-i** (par défaut : 0x6000).

**-O**, **\-\-override**=*SECTION.CLÉ=VALEUR*
:   remplacer une entrée du fichier de configuration. L'option peut être
    répétée. Exemple : **-O system.model=3**

**-s**, **\-\-sym_file**=*FICHIER*
:   lire les symboles et les points d'entrée dans *FICHIER* pour le
    désassembleur des outils de développement.

**-V**, **\-\-version**
:   afficher la version et les options de compilation, puis quitter.

**-v**, **\-\-verbose**
:   afficher plus d'informations sur ce que fait l'émulateur.

## FICHIERS

*\$XDG_CONFIG_HOME/caprice32/cap32.cfg*
:   configuration de l'utilisateur (*~/.config/caprice32/cap32.cfg* si
    XDG_CONFIG_HOME n'est pas défini). Elle est créée au premier lancement,
    en copiant *~/.config/cap32.cfg* ou *~/.cap32.cfg* des versions
    précédentes s'il existe, sinon */etc/cap32.cfg*. La configuration
    enregistrée depuis le menu y est écrite ; les commentaires sont alors
    perdus.

*/etc/cap32.cfg*
:   configuration par défaut du système, jamais modifiée par l'émulateur.

*\$XDG_DATA_HOME/caprice32/*
:   dossiers par défaut **snap**, **cart**, **dsk** et **tape** ouverts par le
    sélecteur de fichiers (*~/.local/share/caprice32/* si XDG_DATA_HOME n'est
    pas défini). Ils sont créés au démarrage.

*\$XDG_PICTURES_DIR*
:   dossier par défaut des captures d'écran (*~/Pictures* s'il n'est pas
    défini dans *~/.config/user-dirs.dirs*).

*\$XDG_DOCUMENTS_DIR/printer.dat*
:   sortie par défaut de l'imprimante (*~/Documents/printer.dat* s'il n'est
    pas défini).

*/usr/share/caprice32/rom/*
:   ROM système des machines CPC et Plus, et ROM du Multiface II.

*/usr/share/caprice32/resources/*
:   images de l'interface, polices et fichiers de correspondance du clavier.

## EXEMPLES

**cap32 ~/cpc/sorcery.dsk ~/cpc/data.dsk**
:   démarrer l'émulateur avec *sorcery.dsk* dans le lecteur A et *data.dsk*
    dans le lecteur B.

**cap32 -O system.model=2 -a 'run"disc' jeu.dsk**
:   émuler un CPC6128 et lancer le programme *disc* de *jeu.dsk*.

## BOGUES

L'émulation du CPC6128+ est incomplète : les interruptions vectorisées et DMA,
les joysticks analogiques et le port imprimante 8 bits ne sont pas émulés.

Les bogues signalés sont listés sur
<https://github.com/ColinPitrat/caprice32/issues>.

## VOIR AUSSI

<https://github.com/ColinPitrat/caprice32>

*/usr/share/doc/caprice32/README.md.gz*, */usr/share/doc/caprice32/README.Debian*

## AUTEURS

Caprice32 a été écrit à l'origine par Ulrich Doewich. Il est maintenu par
Colin Pitrat. L'interface graphique est basée sur wGui de Rob Wiskow.

Cette page de manuel a été écrite pour le paquet Debian à partir de la page
de manuel amont.

## COPYRIGHT

Copyright 1997-2015 Ulrich Doewich, 2016-2025 Colin Pitrat.

This program is free software; you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation; either version 2 of the License, or (at your option) any later
version.
