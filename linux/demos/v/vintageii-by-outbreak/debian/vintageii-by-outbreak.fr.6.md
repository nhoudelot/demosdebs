% vintageii-by-outbreak(6) Version 1.0 | Manuel de Vintage II
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-03

# NOM
vintageii-by-outbreak - Vintage II, démo d'Outbreak classée 1re à la Compusphere 2008

# SYNOPSIS
**vintageii-by-outbreak** [**\-\-help**]

# DESCRIPTION
**Vintage II** est une démo OpenGL du groupe suédois Outbreak, sortie en
juin 2008. Elle a terminé 1re de la compétition demo/intro combinée de la
Compusphere 2008.

La démo s'affiche dans une fenêtre de 1280x720. Le paquet Debian la lance
en mode fenêtré au lieu du plein écran d'origine, gênant avec plusieurs
écrans.

Ce paquet contient l'exécutable 32 bits précompilé de la version d'origine :
sur un système 64 bits, l'architecture i386 doit être activée.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/vintageii-by-outbreak/vintageII.elf*
:   L'exécutable de la démo.

*/usr/share/vintageii-by-outbreak/setup.xml*
:   Réglages de la démo : taille de la fenêtre, plein écran, musique.

*/usr/share/vintageii-by-outbreak/vintageII.dat*, */usr/share/vintageii-by-outbreak/vintageII.ogg*
:   Données et musique de la démo.

# BOGUES
La résolution peut être changée dans *setup.xml*, mais l'image est alors
étirée, comme l'indique le fichier readme.txt amont.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=50831

https://demozoo.org/productions/85884/

# AUTEURS
Vintage II a été réalisée par Outbreak.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
