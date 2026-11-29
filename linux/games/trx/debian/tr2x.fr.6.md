% tr2x(6) Version 1.12 | Manuel utilisateur de TRX
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NOM
**tr2x** - réimplémentation libre de Tomb Raider II

# SYNOPSIS
**tr2x** [*options*]

# DESCRIPTION
**tr2x** lance *Tomb Raider II* (1997) avec le moteur TRX de LostArtefacts :
il exécute **trx \--mod tr2** avec les options données. TRX corrige de
nombreux bogues du jeu original et ajoute un rendu moderne, l'écran large et
les hautes résolutions, des graphismes améliorés et de nombreuses options.

Les données du jeu original sont nécessaires (CD-ROM PC de Tomb Raider II, GOG
ou Steam) : copiez les fichiers *.tr2* de *data/* dans
*~/.local/share/trx/games/tr2/levels/*, *data/main.sfx* dans
*~/.local/share/trx/games/tr2/*, et les dossiers *fmv/* et *music/* dans
*~/.local/share/trx/games/tr2/*. Les niveaux de l'extension Golden Mask vont
dans *~/.local/share/trx/games/tr2-gm/levels/* et son *main.sfx* dans
*~/.local/share/trx/games/tr2-gm/* ; lancez
**tr2x \--mod tr2-gm** pour y jouer.

# OPTIONS
Les options de **trx**(6). Une option **\--mod** donnée à **tr2x** remplace
**tr2**.

# FICHIERS
Voir **trx**(6) et */usr/share/doc/trx/README.Debian*.

# VOIR AUSSI
**trx**(6), **tr1x**(6), **tr3x**(6)

# AUTEURS
TRX est développé par LostArtefacts.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
