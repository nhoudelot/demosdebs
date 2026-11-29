% tr1x(6) Version 1.12 | Manuel utilisateur de TRX
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NOM
**tr1x** - réimplémentation libre de Tomb Raider 1

# SYNOPSIS
**tr1x** [*options*]

# DESCRIPTION
**tr1x** lance *Tomb Raider* (1996) avec le moteur TRX de LostArtefacts : il
exécute **trx \--mod tr1** avec les options données. TRX corrige de nombreux
bogues du jeu original et ajoute un rendu moderne, l'écran large et les hautes
résolutions, des graphismes améliorés et de nombreuses options.

Les données du jeu original sont nécessaires (CD-ROM PC de Tomb Raider, GOG ou
Steam) : copiez les fichiers *.phd* de *data/* dans
*~/.local/share/trx/games/tr1/levels/*, et les dossiers *fmv/* et *music/*
dans *~/.local/share/trx/games/tr1/*. Les quatre niveaux de l'extension
Unfinished Business (*cat.phd*, *egypt.phd*, *end.phd* et *end2.phd*) vont
dans *~/.local/share/trx/games/tr1-ub/levels/* ; lancez
**tr1x \--mod tr1-ub** pour y jouer.

# OPTIONS
Les options de **trx**(6). Une option **\--mod** donnée à **tr1x** remplace
**tr1**.

# FICHIERS
Voir **trx**(6) et */usr/share/doc/trx/README.Debian*.

# VOIR AUSSI
**trx**(6), **tr2x**(6), **tr3x**(6)

# AUTEURS
TRX est développé par LostArtefacts.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
