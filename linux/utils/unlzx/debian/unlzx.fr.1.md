% UNLZX(1) unlzx 2.1 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-25

# NOM

unlzx - extraire ou lister les fichiers des archives LZX de l'Amiga

# SYNOPSIS

**unlzx** [**-v**|**-x**] [**-c**] [*archive* ...]

**unlzx** **-h**|**-V**

# DESCRIPTION

**unlzx** extrait ou liste le contenu des archives LZX, le format de
l'archiveur LZX écrit pour l'Amiga par Jonathan Forbes et Tomi Poutanen.

LZX est un format de compression sans perte fondé sur l'algorithme LZ77 et
le codage de Huffman. Une archive se compose d'entrées stockées (non
compressées) ou compressées. Plusieurs entrées consécutives peuvent être
fusionnées dans un même bloc compressé, ce qui améliore la compression des
petits fichiers.

Les fichiers sont extraits dans le répertoire courant. Les sous-répertoires
enregistrés dans l'archive sont créés si nécessaire, et chaque fichier
extrait reçoit la date de modification enregistrée dans l'archive. Chaque
fichier est vérifié avec la somme de contrôle CRC-32 de son en-tête :
**crc good** ou **crc bad** est affiché après son nom. Une somme incorrecte
est signalée mais n'interrompt pas l'extraction des fichiers suivants.

Par sécurité, les barres obliques en tête des noms enregistrés sont
retirées, et les entrées dont le chemin contient un élément **..** ne sont
pas écrites (leurs données sont tout de même décodées et vérifiées).

Sans option, **unlzx** extrait les archives (**-x**). Si plusieurs archives
sont indiquées, elles sont traitées l'une après l'autre.

# OPTIONS

**-c**, **\--stdin**
:   Lire une archive depuis l'entrée standard. Elle est traitée avant les
    archives indiquées sur la ligne de commande, s'il y en a.

**-v**, **\--list**
:   Lister le contenu des archives sans rien extraire : tailles décompressée
    et compressée, date au format RFC 3339 (heure locale avec son décalage
    UTC), bits de protection Amiga (**hsparwed**), nom et commentaire. La
    taille compressée des entrées fusionnées est affichée **n/a**, suivie
    d'une ligne **Merged** qui donne le total du bloc.

**-x**, **\--extract**
:   Extraire les fichiers dans le répertoire courant. C'est le mode par
    défaut.

**-h**, **\--help**
:   Afficher une aide succincte et quitter.

**-V**, **\--version**
:   Afficher la version et quitter.

# CODE DE RETOUR

**0**
:   Toutes les archives ont été traitées avec succès.

**1**
:   Au moins une archive n'a pas pu être lue ou traitée (fichier absent,
    fichier qui n'est pas une archive LZX, en-tête ou données corrompus,
    erreur d'entrée-sortie).

**2**
:   Utilisation incorrecte (option inconnue ou aucune archive indiquée).

# EXEMPLES

Lister le contenu d'une archive :

    unlzx -v jeu.lzx

Extraire tous les fichiers d'une archive :

    unlzx jeu.lzx

Extraire une archive lue depuis l'entrée standard :

    unlzx -c < jeu.lzx

# BOGUES

LZX enregistre les dates sans fuseau horaire, avec une année comprise entre
1970 et 2033 ; elles sont interprétées comme des heures locales. Certaines
archives récentes contiennent des dates impossibles (mois 13 à 16) : elles
sont listées avec **??????** à la place du décalage UTC, et les fichiers
extraits gardent l'heure courante.

Les commentaires des archives ne sont affichés que par **-v** ; ils ne sont
pas restaurés, pas plus que les bits de protection Amiga.

# VOIR AUSSI

**lha**(1), **unar**(1), **lsar**(1), **xdms**(1)

# AUTEURS

unlzx 1.0 (1998) a été écrit par un auteur inconnu, avec l'aide de Dan
Fraser. Erik Meusel a ajouté la lecture depuis l'entrée standard dans la
version 1.1 (2001). La version 2.0 (2026) est une réécriture en C11 par
Nicolas HOUDELOT, la version 2.1 corrige l'extraction des blocs fusionnés et
ajoute les contrôles de sécurité.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
