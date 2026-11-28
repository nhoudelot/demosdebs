% supa-by-mrp(6) Version 1.2 | Manuels utilisateur de Supa
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mrp
% 2026-11-28

# NOM
**supa-by-mrp** - lancer l'intro 64k Supa de mrp

# SYNOPSIS
**supa-by-mrp** [**-\-help**]

# DESCRIPTION
**Supa** est une intro 64k pour Linux publiée par mrp à The Alternative
Party 2009 (octobre 2009), où elle a terminé 3e de la compétition
Supercomputer.

L'exécutable i386 d'origine est lancé dans une fenêtre via sdl12-compat.
L'intro décompresse sa musique et ses textures au démarrage : le lanceur
l'exécute donc depuis un dossier temporaire privé, supprimé à la fin de
l'intro.

# OPTIONS
**-\-help**
:   Afficher les informations d'utilisation et quitter.

# FICHIERS
*/usr/lib/i386-linux-gnu/supa-by-mrp/supa*
:   L'exécutable d'origine.

# VOIR AUSSI
<https://www.pouet.net/prod.php?which=54039>

# BOGUES
L'exécutable n'existe qu'en i386 : sur amd64, l'architecture i386 doit
être activée (**dpkg -\-add-architecture i386**).

# AUTEURS
**Supa** a été écrite par mrp (code et musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
