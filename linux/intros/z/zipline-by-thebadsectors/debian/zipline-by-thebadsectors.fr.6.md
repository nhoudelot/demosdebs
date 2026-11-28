% zipline-by-thebadsectors(6) Manuel utilisateur de Zipline
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Bad Sectors
% 2026-11-28

# NOM
**zipline-by-thebadsectors** - la commande pour lancer Zipline, une démo de The Bad Sectors

# SYNOPSIS
**zipline-by-thebadsectors** [**\--forcepbo**]

**zipline-by-thebadsectors** **\--help**

# DESCRIPTION
**Zipline** est une courte démo OpenGL de Blueghost, du groupe The Bad Sectors,
réalisée avec le moteur Enthusiast Engine v1.6. Elle est sortie en juin 2020 et
a été classée 2e au Just For Fun 30 Seconds Demo Compo organisé par scene.hu.

La démo s'ouvre sur une fenêtre de configuration :

**Résolution**
:   de 640x480 à 3840x2160, ou la résolution actuelle du bureau.

**Format d'image**
:   automatique, 4:3, 16:9 ou 16:10.

**Fullscreen**, **Antialiasing**, **Music**, **VBO support**
:   plein écran, anticrénelage, musique et VBO, à activer ou désactiver.

**GLSL shaders**
:   le rendu par défaut, qui demande OpenGL 2.0.

**Texture combiners**
:   un rendu de secours pour les très vieilles cartes graphiques (OpenGL 1.3,
    par exemple une GeForce 256). Un effet de post-traitement manque dans ce
    mode.

Cliquez sur **START DEMO** pour lancer la démo. La fréquence moyenne d'images
est affichée sur la sortie standard à la fin de la démo.

# OPTIONS
**\--forcepbo**
:   Utilise les pixel buffer objects même quand la version d'OpenGL est
    inférieure à 2.1. Par défaut, le moteur les désactive dans ce cas, car ils
    peuvent être lents.

**\--help**
:   Affiche l'aide de la commande.

# CONFIGURATION REQUISE
64 Mo de mémoire libre et une carte graphique compatible OpenGL 2.0 (OpenGL 1.3
avec les texture combiners).

# FICHIERS
*/usr/lib/\<multiarch\>/zipline-by-thebadsectors/*
:   l'exécutable de la démo, lancé depuis ce dossier par le lanceur.

*/usr/share/zipline-by-thebadsectors/tbs-zipline.dpk*, */usr/share/zipline-by-thebadsectors/zipline.ogg*
:   l'archive de données et la musique.

# BOGUES
Aucun bogue connu. L'exécutable amont est précompilé et ne demande pas
lui-même la synchronisation verticale.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=85913>

Fiche Demozoo : <https://demozoo.org/productions/279433/>

Site de The Bad Sectors : <https://tbs.untergrund.net/demos.html>

# AUTEURS
Code, graphismes et musique de Blueghost, du groupe The Bad Sectors.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
