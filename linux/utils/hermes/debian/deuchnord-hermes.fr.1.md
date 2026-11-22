% DEUCHNORD-HERMES(1) Version 0.7.1 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Deuchnord
% Novembre 2026

# NOM

deuchnord-hermes - gestionnaire graphique de garanties de produits

# SYNOPSIS

**deuchnord-hermes** [*options Qt*]

# DESCRIPTION

**deuchnord-hermes** (Hermès) est une application graphique libre basée sur
Qt 5 qui gère les garanties de vos produits. Elle permet :

- d'ajouter des produits avec leur nom, une photo, le magasin, la date
  d'achat et la date de fin de garantie (ou une garantie à vie) ;
- de joindre à chaque produit des factures et des fiches de garantie
  (fichiers PDF, JPEG ou PNG), ou de les numériser directement avec un
  scanner pris en charge par SANE ;
- de marquer les produits en service après-vente (SAV) ;
- de rechercher dans la liste des produits ;
- de choisir le dossier où les données sont enregistrées.

L'interface est écrite en français. Une traduction anglaise est utilisée
quand la langue de la session est l'anglais.

La numérisation passe par **scanimage**(1) : la page numérisée est convertie
en fichier PDF puis jointe au produit.

Les données sont enregistrées à la fermeture du programme.

# OPTIONS

**deuchnord-hermes** n'a pas d'option propre. Il accepte les options
standard des applications Qt, par exemple :

**-platform** *nom*
:   Utilise le greffon de plateforme Qt indiqué (**xcb**, **wayland**...).

**-style** *style*
:   Utilise le style de widgets indiqué.

**-reverse**
:   Dispose l'interface de droite à gauche.

# FICHIERS

*~/.config/Deuchnord/Hermes.conf*
:   Configuration, dont le dossier de sauvegarde (*placeSave*).

*$XDG_DATA_HOME/deuchnord-hermes/* (par défaut *~/.local/share/deuchnord-hermes/*)
:   Dossier de données par défaut. Si *~/deuchnord-hermes/* existe déjà
    (données d'une ancienne version), c'est lui qui est utilisé. Un autre
    dossier peut être choisi dans les paramètres.

*deuchnord-hermes/products.hrms*
:   Base des produits (format binaire, Qt QDataStream), avec les documents
    joints.

*deuchnord-hermes/json/\*.json*
:   Un fichier JSON par produit, écrit pour les futures versions d'Hermès.

*deuchnord-hermes/manufacturers.xml*
:   Liste des magasins.

*/usr/share/hermes/translations/*
:   Traductions de l'interface.

# BOGUES

Le projet amont est archivé et son site web n'existe plus. La recherche de
mises à jour et l'entrée de menu de signalement de bogues ont été retirées
du paquet Debian. Signalez les bogues d'empaquetage au mainteneur du paquet.

# VOIR AUSSI

**scanimage**(1)

<https://github.com/Deuchnord/Hermes>

# AUTEURS

Hermès a été écrit par Deuchnord.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Hermès est distribué sous licence MIT. L'empaquetage Debian est distribué
sous la licence publique générale GNU, version 3 ou ultérieure.
