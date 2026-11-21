% aaruremote(1) Version 1.0 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Natalia Portillo
% 2026-11-21

# NOM
**aaruremote** - serveur de périphériques distant pour Aaru, la suite de préservation de données

# SYNOPSIS
**aaruremote**

# DESCRIPTION
**aaruremote** est le composant serveur d'**Aaru**, un outil de création
d'images disque et de préservation des supports de stockage. Il reçoit les
commandes envoyées par une instance Aaru distante, les transmet à un
périphérique local et renvoie les données par TCP/IP.

Il sert à accéder aux périphériques branchés sur des machines qui ne peuvent
pas exécuter Aaru : anciens systèmes, architectures sans .NET ou consoles de
jeu.

Au démarrage, **aaruremote** affiche la version du système d'exploitation et la
liste des adresses IPv4 disponibles, puis attend les connexions sur le port
**6666/TCP** de toutes les interfaces. Il sert un seul client à la fois.

## Privilèges
**aaruremote** a besoin d'un accès brut aux périphériques bloc et SCSI
génériques. Lancé à la main, il doit être exécuté en **root**. Le client peut
demander si le serveur tourne en root et prévient si ce n'est pas le cas.

## Types de périphériques pris en charge
SCSI (lecteurs optiques, disques durs, bandes), ATA (adressage CHS, LBA 28 bits
et LBA 48 bits), ATAPI, SecureDigital et MultiMediaCard. Les informations de bus
sont transmises pour les périphériques USB, FireWire (IEEE 1394) et PCMCIA.

# OPTIONS
**aaruremote** n'accepte aucune option.

# URI DES PÉRIPHÉRIQUES
Depuis un client Aaru, on accède aux périphériques exposés par **aaruremote**
avec l'URI suivante :

    aaru://<ADRESSE_IP>/<CHEMIN_DU_PÉRIPHÉRIQUE>

Par exemple :

    aaru://192.168.1.10/dev/sr0

# EXEMPLES
Lancer le serveur à la main (en root) :

    sudo aaruremote

Depuis Aaru, tester la connexion et lister les périphériques de la machine distante :

    aaru remote 192.168.1.10
    aaru list-devices aaru://192.168.1.10

# SERVICE SYSTEMD
L'unité **aaruremote.service** lance le serveur au démarrage. Elle est activée
et démarrée à l'installation du paquet. Pour la vérifier, l'arrêter ou la
désactiver :

    systemctl status aaruremote
    systemctl disable --now aaruremote

Le service utilise **DynamicUser=yes** : systemd crée un utilisateur temporaire
**aaruremote** avec les groupes supplémentaires **disk** et **cdrom**, qui
donnent accès aux périphériques sans privilèges root. Il redémarre
automatiquement en cas d'échec.

# SÉCURITÉ
Le protocole n'a ni authentification ni chiffrement. Toute personne qui peut
joindre le port 6666 peut envoyer des commandes aux périphériques de stockage de
la machine, y compris des commandes d'écriture. N'utilisez **aaruremote** que
sur un réseau de confiance, ou filtrez le port avec un pare-feu.

# FICHIERS
**/usr/lib/systemd/system/aaruremote.service**
: unité systemd du démon.

**/var/log/aaruremote.log**
: sortie standard et erreurs du service, avec rotation par **logrotate**(8).

# BOGUES
Signalez les bogues sur <https://github.com/aaru-dps/aaruremote/issues>.

# VOIR AUSSI
**systemctl**(1), **logrotate**(8)

Aaru : <https://github.com/aaru-dps/Aaru>

# COPYRIGHT
Copyright © 2019-2026 Natalia Portillo.

**aaruremote** is free software distributed under the terms of the GNU General
Public License version 3 (GPLv3).
