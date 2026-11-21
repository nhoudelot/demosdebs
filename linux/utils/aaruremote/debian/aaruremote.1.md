% aaruremote(1) Version 1.0 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Natalia Portillo
% 2026-11-21

# NAME
**aaruremote** - remote device server for Aaru, the data preservation suite

# SYNOPSIS
**aaruremote**

# DESCRIPTION
**aaruremote** is the server component of **Aaru**, a disk imaging and storage
media preservation tool. It receives commands sent by a remote Aaru instance,
forwards them to a local device, and returns the data over TCP/IP.

Its purpose is to give access to devices attached to machines that cannot run
Aaru directly: older systems, architectures without .NET, or game consoles.

On startup, **aaruremote** prints the version of the operating system and the
list of available IPv4 addresses, then listens for incoming connections on
port **6666/TCP** of all interfaces. It serves one client at a time.

## Privileges
**aaruremote** needs access to raw block and SCSI generic devices. When run
manually, it should be executed as **root**. The client can ask whether the
server runs as root and warns if it does not.

## Supported device types
SCSI (optical drives, hard disks, tapes), ATA (CHS, LBA 28-bit and LBA 48-bit
addressing), ATAPI, SecureDigital and MultiMediaCard. Bus information is
reported for USB, FireWire (IEEE 1394) and PCMCIA devices.

# OPTIONS
**aaruremote** takes no options.

# DEVICE URI
From an Aaru client, devices exposed by **aaruremote** are accessed with the
following URI:

    aaru://<IP_ADDRESS>/<DEVICE_PATH>

For example:

    aaru://192.168.1.10/dev/sr0

# EXAMPLES
Start the server manually (as root):

    sudo aaruremote

From Aaru, test the connection and list the devices of the remote machine:

    aaru remote 192.168.1.10
    aaru list-devices aaru://192.168.1.10

# SYSTEMD SERVICE
The **aaruremote.service** unit runs the server at boot. It is enabled and
started when the package is installed. To check, stop or disable it:

    systemctl status aaruremote
    systemctl disable --now aaruremote

The service runs with **DynamicUser=yes**: systemd allocates a temporary
**aaruremote** user with the supplementary groups **disk** and **cdrom**,
which give access to the devices without root privileges. It restarts
automatically on failure.

# SECURITY
The protocol has no authentication and no encryption. Anyone who can reach
port 6666 can send commands to the storage devices of the machine, including
write commands. Only use **aaruremote** on a trusted network, or restrict the
port with a firewall.

# FILES
**/usr/lib/systemd/system/aaruremote.service**
: systemd unit of the daemon.

**/var/log/aaruremote.log**
: Standard output and error of the service, rotated by **logrotate**(8).

# BUGS
Report bugs at <https://github.com/aaru-dps/aaruremote/issues>.

# SEE ALSO
**systemctl**(1), **logrotate**(8)

Aaru: <https://github.com/aaru-dps/Aaru>

# COPYRIGHT
Copyright © 2019-2026 Natalia Portillo.

**aaruremote** is free software distributed under the terms of the GNU General
Public License version 3 (GPLv3).
