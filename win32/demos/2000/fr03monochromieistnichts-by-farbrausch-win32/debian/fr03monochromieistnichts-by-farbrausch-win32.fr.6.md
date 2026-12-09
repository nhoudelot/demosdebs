% fr03monochromieistnichts-by-farbrausch-win32(6) Manuel de fr-03: monochromie ist nichts
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-08

# NOM
fr03monochromieistnichts-by-farbrausch-win32 - lanceur de la démo fr-03: monochromie ist nichts de Farbrausch

# SYNOPSIS
**fr03monochromieistnichts-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr03monochromieistnichts-by-farbrausch-win32** lance *fr-03:
monochromie ist nichts*, une démo Windows de Farbrausch, présentée dans
la compétition « PC demo » de la Mekka & Symposium 2000 (non classée).

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le DirectDraw et le Direct3D 7 de Wine. Une
fenêtre de réglages s'ouvre d'abord : gardez les réglages par défaut
(« DirectDraw HAL », le périphérique Direct3D 7 T&L de Wine, 640x480x16),
puis lancez la démo.

La démo écrit un journal de débogage, fvs32dbg.txt, dans son propre
dossier. Le lanceur en copie un vide dans
*/tmp/fr03monochromieistnichts-by-farbrausch-win32/*, vers lequel pointe
le fichier installé, et le supprime à la fin de la démo : la démo plante
quand elle ne peut pas écrire ce fichier.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran, sans gamescope.
    Exemple : `APP_RES=800x600 fr03monochromieistnichts-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode choisi dans la fenêtre de réglages.

# FICHIERS
*/usr/share/win32/apps/fr03monochromieistnichts-by-farbrausch-win32/*
:   Les fichiers de la démo : fvs32.exe, IMS.DLL (le lecteur de musique),
    OBJEKT.PAQ, Scene.scr, fvs32dbg.txt.init (le journal de débogage vide)
    et le lien fvs32dbg.txt.

*/tmp/fr03monochromieistnichts-by-farbrausch-win32/fvs32dbg.txt*
:   Le journal de débogage écrit par la démo pendant qu'elle tourne.

*/etc/fr03monochromieistnichts-by-farbrausch-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1403

# AUTEURS
fr-03: monochromie ist nichts a été réalisée par Farbrausch : code par
Torus, Yoda, Ryg, Chaos et kb, graphismes par ck et Fiver, musique par rp.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
