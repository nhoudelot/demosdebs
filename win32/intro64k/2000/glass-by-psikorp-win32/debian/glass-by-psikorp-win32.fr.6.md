% glass-by-psikorp-win32(6) Manuel de glass
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,psikorp
% 2026-12-08

# NOM
glass-by-psikorp-win32 - lanceur de l'intro glass de Psikorp

# SYNOPSIS
**glass-by-psikorp-win32** [**\--help** | **\--version**]

# DESCRIPTION
**glass-by-psikorp-win32** lance *glass*, une intro Windows de 64 Ko de
Psikorp, classée 1re de la compétition « combined 64k intro » de The
Gathering 2000.

L'exécutable Windows utilise OpenGL. Il est lancé avec **wine**(1), dans
le préfixe Wine *~/.wine*, et ses appels OpenGL vont au pilote OpenGL du
système : dxvk et d7vk, qui ne traduisent que Direct3D, ne servent pas.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'intro dans un bureau virtuel Wine de cette taille.
    Exemple : `APP_RES=800x600 glass-by-psikorp-win32`

# FICHIERS
*/usr/share/win32/apps/glass-by-psikorp-win32/*
:   L'exécutable de l'intro, glAss.exe.

*/etc/glass-by-psikorp-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=94

# AUTEURS
glass a été réalisée par Psikorp, en Suède.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
