# RPM .spec file for Defendguin
#
# by Bill Kendrick
# bill@newbreedsoftware.com
# https://www.newbreedsoftware.com/defendguin/

# June 6, 2000 - December 30, 2026

Name: defendguin
Summary: A bidirectionally scrolling space game based on Defender.
Version: 0.0.14
Release: 1
Copyright: GPL
Group: Games/Arcade
Source: https://www.newbreedsoftware.com/ftp/unix/x/defendguin/defendguin-0.0.14.tar.gz
URL: https://www.newbreedsoftware.com/defendguin/
Packager: Bill Kendrick <bill@newbreedsoftware.com>

AutoReqProv: no
Requires: SDL >= 1.1
Requires: SDL_mixer >= 1.0

%description
A certain monopoly-owning bad guy has been cloned hundreds of times by
an unknown alien race.  They are now attacking earth, kidnapping little
penguinoids and converting them into mutants.  Helping them on their way
are some other nasty alien ships, of which there are plenty.

%prep
%setup

%build
make

%install
make install

%files
%doc AUTHORS.txt
%doc CHANGES.txt
%doc COPYING.txt
%doc INSTALL.txt
%doc README.txt
%doc TODO.txt
%doc defendguin.lsm
/usr/local/share/defendguin/
/usr/local/bin/defendguin
/usr/local/man/man6/defendguin.6
