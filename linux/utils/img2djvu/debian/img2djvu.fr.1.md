% img2djvu(1) Version 20191007 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexey Shipunov
% 2026-11-22

# NOM

**img2djvu** - encodeur DjVu en une passe pour un dossier d'images

# SYNOPSIS

**img2djvu** [*options*] *dossier*

**img2djvu** **-h**|**\--help**

**img2djvu** **-V**

# DESCRIPTION

**img2djvu** convertit chaque image de *dossier* en page DjVu et les
assemble en un seul document, *dossier*.djvu, écrit dans le dossier
courant. *dossier* doit être un chemin relatif ; les sous-dossiers et les
fichiers qui ne sont pas des images sont ignorés. Les pages sont triées par
nom de fichier.

Chaque page est d'abord convertie en PNM (avec **tifftopnm**(1) pour les
fichiers TIFF s'il est installé, sinon avec **convert**(1) d'ImageMagick),
puis encodée selon son contenu :

- pages en noir et blanc avec **cjb2**(1), ou **minidjvu**(1) avec l'option **-m** ;
- pages ayant moins de couleurs que le seuil **-t** avec **cpaldjvu**(1) ;
- autres pages en couleur avec **c44**(1), ou avec séparation des calques
  et segmentation forcée avec l'option **-l**.

La progression est affichée pour chaque fichier : un point (**.**) pour un
fichier ignoré, et des chevrons autour du type de page pour une image :
**B** (cjb2) ou **M** (minidjvu) pour le noir et blanc, **C** (c44),
**F** (cpaldjvu) ou **L** (séparation des calques) pour la couleur. Le
nombre de chevrons indique l'agressivité.

# OPTIONS

**-a** *0*|*1*|*2*
:   Agressivité des encodeurs : 0 n'est pas agressif, 1 est agressif
    (nettoyage), 2 est très agressif (avec pertes). Vérifiez bien le
    résultat avec 2 : des artefacts peuvent apparaître. Défaut : 0.

**-c** *0*|*1*
:   Dossier des fichiers temporaires : 0 pour */tmp*, 1 pour le dossier
    courant. Défaut : 0.

**-d** *ppp*
:   Résolution des pages, en points par pouce. Toutes les images devraient
    avoir la même résolution. Défaut : 300.

**-e** *moteur*
:   Moteur d'OCR utilisé par **ocrodjvu**(1), par exemple *cuneiform* ou
    *tesseract*. L'OCR n'a lieu que si **-e** et **-r** sont tous deux
    donnés. Défaut : vide (pas d'OCR).

**-j** *tâches*
:   Nombre de tâches d'OCR en parallèle. Défaut : 1.

**-l** *facteur*
:   Si différent de 0, les pages en couleur passent par une séparation des
    calques et une segmentation forcée : le noir pur devient le calque de
    texte, les autres couleurs un fond sous-échantillonné par *facteur*
    (un entier de 1 à 12 ; 2, 3 ou 4 sont les meilleurs choix). Prévu pour
    la sortie en mode mixte de Scan Tailor. Défaut : 0.

**-m** *pages*
:   Si différent de 0, encode les pages en noir et blanc avec
    **minidjvu**(1), avec un dictionnaire partagé pour *pages* pages, au
    lieu de **cjb2**(1). Les noms de fichiers et de dossiers ne doivent pas
    contenir d'espaces. Défaut : 0.

**-p** *"options"*
:   Options ImageMagick appliquées au calque de couleur avec **-l**. Une
    chaîne vide désactive ce traitement. Défaut : *"-contrast -blur 0x1"*.

**-r** *langue*
:   Langue d'OCR passée à **ocrodjvu**(1), par exemple *rus* ou *eng*.
    Défaut : vide (pas d'OCR).

**-t** *couleurs*
:   Si différent de 0, les pages en couleur qui ont moins de *couleurs*
    couleurs sont encodées avec **cpaldjvu**(1). 0 saute le comptage des
    couleurs (beaucoup plus rapide) et envoie toutes les pages en couleur à
    **c44**(1). Défaut : 129.

**-v** *0*|*1*
:   Si différent de 0, **minidjvu**(1) est bavard. Défaut : 0.

**-h**, **\--help**
:   Affiche l'aide et quitte.

**-V**
:   Affiche la version et quitte.

# CODE DE RETOUR

**0** en cas de succès, **1** pour une erreur d'utilisation ou un
programme manquant, **2** quand l'encodage a échoué (le dossier temporaire
est alors conservé et son nom est affiché).

# EXEMPLES

**img2djvu -d 600 out**
:   Crée *out.djvu* à partir des images de *out/* à 600 ppp.

**img2djvu -a 2 -m 20 out**
:   Sortie très compacte avec des dictionnaires minidjvu de 20 pages.

**img2djvu -l 1 -r rus -e cuneiform -j 2 -a 1 out**
:   Séparation des calques, puis deux tâches d'OCR avec Cuneiform en russe.

# NOTES

Les noms de dossier absolus ne sont pas acceptés. Les noms de fichiers
fixent l'ordre des pages : renommez les fichiers dans l'ordre et
n'utilisez que *[0-9a-z_-]* dans les noms. L'option **-l** n'est conseillée
que pour des pages produites par Scan Tailor.

# BOGUES

L'OCR demande **ocrodjvu**, qui n'est plus empaqueté par Debian ni Ubuntu.
Signalez les bogues amont sur <https://github.com/ashipunov/img2djvu/issues>.

# VOIR AUSSI

**cjb2**(1), **c44**(1), **cpaldjvu**(1), **djvm**(1), **djvumake**(1),
**minidjvu**(1), **tifftopnm**(1), **convert**(1), **ocrodjvu**(1)

/usr/share/doc/img2djvu/README

# AUTEURS

img2djvu a été écrit par Alexey Shipunov, avec des contributions de membres
de forum.ru-board.com.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

img2djvu est dans le domaine public.
