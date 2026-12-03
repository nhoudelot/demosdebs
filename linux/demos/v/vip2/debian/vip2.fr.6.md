% vip2(6) Version 1.2 | Manuel de VIP 2
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Popsy Team
% 2026-12-03

# NOM
vip2 - VIP 2, démo de Popsy Team classée 1re à la Takeover 2000

# SYNOPSIS
**vip2** [**-windowed** | **-fullscreen**] [**-***LARGEUR***x***HAUTEUR*] [**-16** | **-32**] [**-z16** | **-z24** | **-z32**]

**vip2** **-help**

# DESCRIPTION
**VIP 2** est une démo OpenGL du groupe français Popsy Team, sortie en
juin 2000. Elle a terminé 1re de la compétition démo PC de la Takeover 2000.

Il s'agit du portage Linux (version 1.2) de Sesse/Excess, porté vers SDL2
pour le paquet Debian. La fenêtre peut être redimensionnée : l'image garde
son ratio 4:3, avec des bandes noires autour.

# OPTIONS
**-windowed**
:   Affiche la démo dans une fenêtre (par défaut).

**-fullscreen**
:   Affiche la démo en plein écran, à la résolution du bureau.

**-640x480**, **-800x600**, **-1024x768**, **-1152x864**, **-1280x720**, **-1280x960**, **-1280x1024**, **-1400x1050**, **-1440x900**, **-1600x1200**, **-1920x1080**, **-3840x2160**
:   Choisit la taille initiale de la fenêtre (par défaut : 640x480).

**-16**, **-32**
:   Choisit la profondeur de couleur (par défaut : 32).

**-z16**, **-z24**, **-z32**
:   Choisit la profondeur du Z-buffer (par défaut : 16).

**-help**
:   Affiche la liste des options et quitte. Toute option inconnue fait de même.

# TOUCHES
**Échap**, **q**, clic de souris
:   Quitte la démo. Fermer la fenêtre quitte aussi.

**f**
:   Bascule entre plein écran et fenêtre.

# FICHIERS
*/usr/share/vip2/datas/*
:   Textures, scènes 3D et musique de la démo.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=10

https://www.sesse.net/vip2-linux/

# AUTEURS
VIP 2 a été réalisée par Popsy Team <u2popsy@free.fr>. Le portage Linux a
été réalisé par Sesse/Excess.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
