% exe2adf(1) Version 0.3e | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bonefish/Reality
% 2026-11-22

# NOM

exe2adf - créer une image de disquette Amiga ADF amorçable à partir d'un exécutable

# SYNOPSIS

**exe2adf** *programme*

**exe2adf** **-i** *programme* [**-a** *image.adf*] [**-l** *étiquette*]
[**-t** *lisezmoi.txt* [**-c**]] [**-k**] [**-w**] [**-p** *couleurs*]
[**-d** *dossier*] [**-b** *bootblock*] [**-0**]

# DESCRIPTION

**exe2adf** écrit un exécutable AmigaDOS (format hunk, en général nommé
*.exe* dans la demoscene) dans une nouvelle image ADF (Amiga Disk File).
L'image est une disquette double densité amorçable (880 Ko, système de
fichiers OFS). Sa *S/startup-sequence* lance le programme au démarrage :
l'image peut donc servir directement dans un émulateur Amiga comme
**fs-uae**(1), être écrite sur une vraie disquette, ou être copiée sur un
émulateur de lecteur Gotek.

Des options permettent d'afficher un fichier texte avant le lancement du
programme, d'avoir une console de 80 colonnes, de choisir la palette de la
console et du pointeur, d'ajouter toute une arborescence de fichiers ou
d'installer un bootblock personnalisé.

Dans la première forme (mode rapide), l'image porte le nom du programme
avec l'extension *.adf* : **exe2adf Demo.exe** crée *Demo.adf*.

Lancé sans argument, **exe2adf** affiche son mode d'emploi et des exemples.

**exe2adf** a été écrit par Bonefish du groupe de démo Reality. Ce paquet
fournit le binaire Linux amont, en version 0.3e.

# OPTIONS

**-i** *programme*, **\-\-input** *programme*
:   Exécutable AmigaDOS à placer sur la disquette. Obligatoire, sauf en
    mode rapide.

**-a** *image.adf*, **\-\-adf** *image.adf*
:   Nom de l'image ADF à créer. Un fichier existant est écrasé sans
    avertissement. Par défaut : *exe2adf_floppy.adf*.

**-l** *étiquette*, **\-\-label** *étiquette*
:   Nom de volume de la disquette. Mettez-le entre guillemets s'il contient
    des espaces. Par défaut : *exe2adf*.

**-t** *lisezmoi.txt*, **\-\-txt** *lisezmoi.txt*
:   Fichier texte affiché dans la console AmigaDOS (avec la commande
    **type**, copiée dans *C/*) avant le lancement du programme.

**-c**, **\-\-cls**
:   Effacer l'écran avant d'afficher le fichier texte. Utile seulement avec
    **\-\-txt** ; une petite commande **cls** est copiée dans *C/*.

**-k**, **\-\-add21k**
:   Libérer 21 Ko de mémoire avant de charger le reste de la disquette, en
    lançant au démarrage une commande **add21k** (copiée dans *C/*).

**-w**, **\-\-wide**
:   Utiliser une console AmigaDOS de 80 colonnes au lieu des 60 colonnes
    par défaut. Un fichier *devs/system-configuration* est écrit sur la
    disquette.

**-p** *couleurs*, **\-\-palette** *couleurs*
:   Définir la palette de la console AmigaDOS, écrite dans
    *devs/system-configuration*. *couleurs* est une liste d'au plus sept
    valeurs RVB 12 bits en hexadécimal (**000** à **fff**), séparées par des
    virgules, dans cet ordre :

    1. arrière-plan (obligatoire)
    2. premier plan (obligatoire)
    3. icône de réduction
    4. curseur
    5. couleur principale du pointeur de la souris
    6. ombre du pointeur
    7. reflet du pointeur

**-d** *dossier*, **\-\-directory** *dossier*
:   Copier le contenu de *dossier*, récursivement, à la racine de la
    disquette, à côté du programme. Utile pour les fichiers de données
    chargés par le programme.

**-b** *bootblock*, **\-\-bootblock** *bootblock*
:   Installer le fichier indiqué comme bootblock de la disquette, à la
    place du bootblock AmigaDOS standard.

**-0**
:   Après la création de l'image, afficher la carte d'allocation des
    secteurs de la disquette.

# EXEMPLES

Mode rapide, crée *intro.adf* :

    exe2adf intro.exe

Choisir le nom de l'image et du volume :

    exe2adf -i intro.exe -l madisquette -a disquette.adf
    exe2adf --input intro.exe --label madisquette --adf disquette.adf

Afficher un fichier texte sur un écran effacé, et libérer 21 Ko avant le
chargement :

    exe2adf -i intro.exe -l madisquette -t lisezmoi.txt -a disquette.adf -k -c

Couleurs de la console seulement :

    exe2adf -i intro.exe -t lisezmoi.txt -a disquette.adf -p 000,fff,00f,f0f

Couleurs de la console et du pointeur de la souris :

    exe2adf -i intro.exe -t lisezmoi.txt -a disquette.adf \
            -p 000,fff,00f,f0f,888,444,fff

Ajouter les fichiers de données d'une démo :

    exe2adf -i demo.exe -d data -a demo.adf

# CODE DE RETOUR

**exe2adf** renvoie 0, même quand il signale une erreur (voir **BOGUES**).

# BOGUES

Il n'y a pas d'option **\-\-help** ni **\-\-version** : lancez **exe2adf**
sans argument pour lire son mode d'emploi. La version est affichée sur la
première ligne de chaque exécution.

Le code de retour vaut toujours 0, même quand le fichier d'entrée n'existe
pas. Un fichier **\-\-txt** absent est ignoré sans message.

**exe2adf** plante (erreur de segmentation) quand l'image ADF ne peut pas
être écrite, par exemple dans un dossier absent ou en lecture seule.

Le code source n'est pas disponible : ces bogues ne peuvent pas être
corrigés dans le paquet Debian.

# VOIR AUSSI

**fs-uae**(1)

<https://www.exe2adf.com/>

# AUTEURS

exe2adf a été écrit par Bonefish/Reality.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

exe2adf is Copyright 2015-2017 Bonefish/Reality. It is a free download from
the upstream web site, which states no license.
