% DEUCHNORD-HERMES(1) Version 0.7.1 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Deuchnord
% November 2026

# NAME

deuchnord-hermes - graphical manager for product warranties

# SYNOPSIS

**deuchnord-hermes** [*Qt options*]

# DESCRIPTION

**deuchnord-hermes** (Hermes) is a free and open-source Qt 5 graphical
application to manage your products' warranties. It allows you to:

- add products with their name, picture, shop, purchase date and warranty
  end date (or a lifetime warranty),
- attach invoices and warranty certificates (PDF, JPEG or PNG files) to each
  product, or scan them directly with a SANE scanner,
- mark products currently in after-sales service (SAV),
- search through your product list,
- choose the folder where the data is stored.

The interface is written in French. An English translation is used when the
language of the session is English.

Scanning uses **scanimage**(1): the scanned page is converted to a PDF file
and attached to the product.

Data is saved when the program quits.

# OPTIONS

**deuchnord-hermes** has no option of its own. It accepts the standard
options of Qt applications, for example:

**-platform** *name*
:   Use the given Qt platform plugin (**xcb**, **wayland**...).

**-style** *style*
:   Use the given widget style.

**-reverse**
:   Use a right-to-left layout.

# FILES

*~/.config/Deuchnord/Hermes.conf*
:   Settings, including the storage folder (*placeSave*).

*$XDG_DATA_HOME/deuchnord-hermes/* (default *~/.local/share/deuchnord-hermes/*)
:   Default data folder. If *~/deuchnord-hermes/* already exists (data from
    an older version), it is used instead. Another folder can be chosen in
    the settings.

*deuchnord-hermes/products.hrms*
:   Product database (binary format, Qt QDataStream), including the attached
    documents.

*deuchnord-hermes/json/\*.json*
:   One JSON file per product, written for future versions of Hermes.

*deuchnord-hermes/manufacturers.xml*
:   List of shops.

*/usr/share/hermes/translations/*
:   Translations of the interface.

# BUGS

The upstream project is archived and its website no longer exists. The
update check and the bug report menu entry were removed from the Debian
package. Report packaging bugs to the package maintainer.

# SEE ALSO

**scanimage**(1)

<https://github.com/Deuchnord/Hermes>

# AUTHORS

Hermes was written by Deuchnord.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Hermes is released under the MIT license. The Debian packaging is released
under the GNU General Public License, version 3 or later.
