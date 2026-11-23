% PROJECTX(1) Project X 0.91.0.10 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% Novembre 2026

# NOM

projectx - démultiplexeur et outil de réparation de flux DVB

# SYNOPSIS

**projectx**

**projectx** [*OPTION*...] *FICHIER*...

# DESCRIPTION

**Project X** est un outil Java qui démultiplexe, nettoie et répare les
enregistrements DVB (Digital Video Broadcasting). Il lit les flux de
transport MPEG-1/2 (TS), les flux de programme (PS, VOB, MPG), les fichiers
PVA et les enregistrements de divers décodeurs (Dreambox, Topfield, VDR),
montre ce qui s'est mal passé pendant la réception, et écrit des flux
élémentaires (vidéo, audio, sous-titres, télétexte) ou des fichiers
remultiplexés.

Sans argument, **projectx** ouvre son interface graphique.

Avec des arguments, **projectx** fonctionne en ligne de commande : il
traite les *FICHIER*s d'entrée avec les réglages courants, affiche ses
messages sur la sortie standard puis se termine. L'interface graphique
n'est pas chargée, sauf avec **-gui**. Les options et les fichiers d'entrée
peuvent être écrits dans n'importe quel ordre.

Un fichier d'entrée dont le nom se termine par **.bfl** ou **.tpl** est lu
comme une liste de traitement : chaque ligne du fichier est le nom d'un
fichier d'entrée.

En ligne de commande, les réglages ne sont pas enregistrés à la sortie,
sauf avec **-saveini**.

# OPTIONS

## Options générales

**-?**
:   Affiche la version, l'environnement Java et un court résumé de
    l'utilisation, puis se termine.

**-gui**
:   Ouvre l'interface graphique avec les fichiers d'entrée et les options
    donnés sur la ligne de commande.

**-ini** *FICHIER*
:   Utilise le fichier de configuration *FICHIER* au lieu du fichier par
    défaut. Le fichier doit exister, sinon **projectx** s'arrête avec le
    code de sortie 1.

**-saveini**
:   Enregistre à la sortie, dans le fichier de configuration actif, les
    réglages modifiés sur la ligne de commande.

**-set** *CLÉ*=*VALEUR*
:   Donne la valeur *VALEUR* à la clé de configuration *CLÉ* pour ce
    lancement. Les clés sont celles du fichier de configuration, par
    exemple **-set ExportPanel.SplitSize.Value=4000**. Cette option peut
    être répétée.

**-log**
:   Écrit le fichier journal normal à côté des fichiers de sortie.

**-webif**
:   Démarre le serveur web intégré, qui permet de suivre et de piloter
    Project X à distance. Son port est le réglage
    **NetPanel.WebServerPort**. En ligne de commande, **projectx** reste
    alors lancé comme serveur au lieu de traiter les fichiers d'entrée.

## Action

Une seule action est utilisée. Sans aucune de ces options, c'est l'action
enregistrée dans la configuration qui s'applique (démultiplexage par
défaut).

**-demux**
:   Démultiplexe l'entrée en flux élémentaires.

**-tovdr**
:   Remultiplexe l'entrée en enregistrement VDR.

**-tom2p**
:   Remultiplexe l'entrée en flux de programme MPEG-2 (M2P).

**-topva**
:   Remultiplexe l'entrée en fichier PVA.

**-tots**
:   Remultiplexe l'entrée en flux de transport MPEG-2 (TS).

**-filter**
:   Garde seulement les paquets des flux sélectionnés, sans
    remultiplexer.

## Entrée et sortie

**-out** *DOSSIER*
:   Écrit les fichiers de sortie dans *DOSSIER*, qui doit déjà exister.

**-name** *NOM*
:   Utilise *NOM* comme nom de base des fichiers de sortie.

**-id** *PID*[,*PID*...]
:   Traite seulement les identifiants de flux (PID) listés. Chaque valeur
    est un nombre décimal, ou hexadécimal commençant par **0x**.

**-cut** *FICHIER*
:   Lit les points de coupe dans le fichier texte *FICHIER*, un point par
    ligne. Les lignes commençant par **(** sont ignorées, et une ligne
    **CutMode=***N* choisit le mode de coupe.

**-chp** *FICHIER*
:   Lit les points de chapitre dans le fichier texte *FICHIER*, un point
    par ligne.

**-split** *TAILLE*
:   Découpe les fichiers de sortie tous les *TAILLE* mégaoctets.

## Fichiers de projet DVD2AVI

**-dvx1**
:   Crée un fichier de projet DVD2AVI (**.d2v**) pendant le
    démultiplexage.

**-dvx2**
:   Comme **-dvx1**, et ajoute un en-tête RIFF WAVE aux fichiers audio AC-3
    (**.ac3.wav**).

**-dvx3**
:   Comme **-dvx1**, et ajoute un en-tête RIFF WAVE aux fichiers audio MPEG
    (**.mpa.wav**).

**-dvx4**
:   Comme **-dvx1**, et ajoute un en-tête RIFF WAVE aux fichiers audio AC-3
    et MPEG.

# CODE DE SORTIE

**0**
:   Succès.

**1**
:   Le fichier de configuration donné avec **-ini** est introuvable, une
    erreur a arrêté le traitement, ou une erreur inattendue s'est
    produite.

**2**
:   Aucun fichier d'entrée n'a été donné en ligne de commande.

# FICHIERS

*$XDG_CONFIG_HOME/project-x/projectx.conf*
:   Fichier de configuration de l'utilisateur,
    *~/.config/project-x/projectx.conf* si **XDG_CONFIG_HOME** n'est pas
    défini. Il est créé au premier lancement.

*$XDG_CONFIG_HOME/project-x/pjxresources_*\**.properties*
:   Traductions supplémentaires ou modifiées de l'interface.

*~/.projectx/*
:   Dossier de configuration des anciennes versions. Le paquet Debian le
    déplace vers *$XDG_CONFIG_HOME/project-x/* au premier lancement. Un
    ancien fichier *~/X.ini* est aussi déplacé vers *projectx.conf*.

*/usr/share/doc/project-x/htmls/*
:   Documentation amont, avec la référence de la ligne de commande
    (*cli.html*) et une FAQ.

# ENVIRONNEMENT

**XDG_CONFIG_HOME**
:   Dossier de base du dossier de configuration (par défaut *~/.config*).

**JAVA_HOME**, **JAVA_BINDIR**
:   Environnement Java utilisé par le lanceur **java-wrappers**.

**JAVA_ARGS**
:   Options supplémentaires passées à la machine virtuelle Java, par
    exemple **JAVA_ARGS=-Xmx2g** pour autoriser plus de mémoire.

# EXEMPLES

Démultiplexer un enregistrement dans */tmp/out* :

    projectx -demux -out /tmp/out enregistrement.ts

Convertir un enregistrement en flux de programme MPEG-2, découpé tous les
4000 Mo :

    projectx -tom2p -split 4000 enregistrement.ts

Ouvrir l'interface graphique avec deux fichiers chargés :

    projectx -gui partie1.ts partie2.ts

# BOGUES

Cette version de Project X date de février 2014. Les bogues peuvent être
signalés au gestionnaire amont : <https://sourceforge.net/p/project-x/bugs/>.

# VOIR AUSSI

**java**(1)

# AUTEURS

Project X a été écrit par dvb.matt, avec des contributions de TheHorse,
java.lang, R-One, ghost, roehrist, pstorch, chrisg, jazzydane, Kano, RoEn,
catapult, Bonni, MartinR et d'autres.

Paquet Debian/Ubuntu réalisé par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Project X is free software, released under the GNU General Public License,
version 2 or later.
