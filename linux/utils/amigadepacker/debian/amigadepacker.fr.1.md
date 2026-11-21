% AMIGADEPACKER(1) amigadepacker 0.04 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Heikki Orsila <heikki.orsila@iki.fi>
% 2026-11-21

# NOM

amigadepacker - décompresser des fichiers compactés avec des compacteurs Amiga

# SYNOPSIS

**amigadepacker** [**-p**] [*FICHIER*...]

**amigadepacker** **-c** [**-p**] [*FICHIER*]

**amigadepacker** **-o** *FICHIER_SORTIE* [**-p**] [*FICHIER*]

**amigadepacker** **-h** | **-v**

# DESCRIPTION

**amigadepacker** décompresse les fichiers compactés avec les compacteurs
Amiga suivants :

**PowerPacker** (PP20 et PX20 chiffré)
:   Compacteur très répandu à l'époque de l'Amiga, très utilisé pour les
    modules musicaux.

**XPK SQSH**
:   Méthode « squash » de la bibliothèque XPK (eXternal PacKer).

**MMCMP**
:   Compression de modules musicaux, reconnue par la signature « ziRCONia ».

**StoneCracker 4.04** (S404)
:   Compacteur issu de la scène démo Amiga.

Le format est reconnu d'après le contenu du fichier, et non d'après son nom.
L'outil sert notamment à jouer des modules musicaux Amiga compactés avec
**uade123**(1).

Si aucun *FICHIER* n'est donné, les données compactées sont lues sur l'entrée
standard et les données décompressées sont écrites sur la sortie standard.

Si un ou plusieurs *FICHIER*s sont donnés, chacun est décompressé sur place :
les données décompressées sont écrites dans un fichier temporaire du même
dossier, qui remplace ensuite le fichier compacté. Le fichier garde ses
permissions. Les fichiers dans un format non pris en charge ne sont pas
modifiés.

Avec **-c** ou **-o**, un seul *FICHIER* peut être donné, et il n'est pas
modifié.

**amigadepacker** peut aussi déchiffrer les fichiers PowerPacker chiffrés
(PX20) en essayant toutes les clés possibles. Cela prend de quelques secondes
à environ une heure.

# OPTIONS

**-c**, **\-\-stdout**
:   Écrit les données décompressées sur la sortie standard au lieu de
    remplacer *FICHIER*. Incompatible avec **-o**.

**-h**, **\-\-help**
:   Affiche une aide courte et quitte.

**-o** *FICHIER_SORTIE*, **\-\-output-file**=*FICHIER_SORTIE*
:   Écrit les données décompressées dans *FICHIER_SORTIE* au lieu de
    remplacer *FICHIER*. *FICHIER_SORTIE* est supprimé si la décompression
    échoue.

**-p**, **\-\-pretend**
:   Ne décompresse rien. Affiche sur la sortie d'erreur le nom et le format
    de chaque fichier compacté. Sert à rechercher des fichiers compactés.

**-v**, **\-\-version**
:   Affiche la version et quitte.

Le nom et le format de chaque fichier compacté sont toujours affichés sur la
sortie d'erreur.

# CODE DE RETOUR

**0**
:   Tous les fichiers ont été décompressés, ou **-p**, **-h** ou **-v** a été
    donné avec des arguments valides.

**1**
:   Au moins un fichier n'était pas dans un format pris en charge, était
    corrompu ou n'a pas pu être écrit, ou les options étaient invalides.

# EXEMPLES

Décompresser un fichier sur place :

    amigadepacker mod.foo

Décompresser depuis l'entrée standard vers la sortie standard :

    amigadepacker < mod.foo > mod.foo.unpacked

Décompresser dans un autre fichier en gardant le fichier compacté :

    amigadepacker -o mod.foo.unpacked mod.foo

Trouver tous les fichiers compactés d'un dossier sans les décompresser :

    find /path/ -type f -print0 | xargs -0 amigadepacker --pretend --

# BOGUES

Un fichier corrompu n'est détecté que si le format le permet : un fichier
endommagé peut se décompresser sans erreur en données fausses.

Signalez les bogues du programme sur <https://gitlab.com/heikkiorsila/amigadepacker/-/issues>.

# VOIR AUSSI

**uade123**(1), **lha**(1), **unadf**(1), **unlzx**(1), **xdms**(1)

# COPYRIGHT

**amigadepacker** is Copyright (C) 2005-2008 Heikki Orsila, and is distributed
under the terms of the GNU General Public License, version 2 or later.

- Décompresseur XPK SQSH de Bert Jahn, modifié par Claudio Matsuoka et
  Sipos Attila (GPL).
- Décompresseur MMCMP d'Olivier Lapicque, modifié par Claudio Matsuoka
  (GPL version 2 ou ultérieure).
- Décompresseur et déchiffreur PowerPacker de Stuart Caie (domaine public).
- Décompresseur StoneCracker S404 de Jouni « Mr.Spiv » Korhonen (domaine
  public).

Cette page de manuel a été écrite pour le projet Debian.
