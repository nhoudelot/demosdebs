% cryonicsweare-by-cryonics-win32(6) Manuel de Cryonics we are
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Cryonics
% 2026-12-08

# NOM
cryonicsweare-by-cryonics-win32 - lanceur de l'intro Cryonics we are de Cryonics

# SYNOPSIS
**cryonicsweare-by-cryonics-win32** [**\--help** | **\--version**]

# DESCRIPTION
**cryonicsweare-by-cryonics-win32** lance *Cryonics we are*, une intro
Windows de 64 Ko de Cryonics, classée 1re de la compétition « combined
64k intro » de la Dreamhack 2001.

L'exécutable Windows, qui utilise OpenGL, est lancé avec **wine**(1),
dans le préfixe Wine *~/.wine*.

L'intro demande d'abord, dans une petite boîte de dialogue, si elle doit
tourner en plein écran : répondez **Oui** pour le plein écran, ou
**Non** pour une fenêtre de 640x480. Les boutons suivent la langue du
bureau.

Quand **gamescope**(1) est installé, l'intro tourne dans gamescope, qui
l'affiche en plein écran en gardant son ratio 4:3 (bandes noires), sans
changer le mode de l'écran, quelle que soit la réponse.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**
:   Avec une taille comme *800x600*, lance l'intro dans un bureau
    virtuel Wine de cette taille, sans gamescope.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    l'intro passe elle-même l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/cryonicsweare-by-cryonics-win32/*
:   L'exécutable de l'intro, we_are_cryonics.exe.

*/etc/cryonicsweare-by-cryonics-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, en plein écran, l'écran passe en 640x480, mode étiré sur
toute la largeur d'un écran large.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=4591

# AUTEURS
Cryonics we are a été réalisée par Cryonics : code et musique par
Steffo, graphismes par Java.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
