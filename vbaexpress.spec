Summary: A VisualBoyAdvance frontend to configure the emulator easily
Summary(fr): Un frontend pour VisualBoyAdvance afin de le configurer facilement
Name: vbaexpress
Version: 1.3
Release: 1
License: GPL
Group: Documentation
Packager: Asher256 
Source0: http://vbaexpress.tuxfamily.org/%{name}-%{version}.tar.gz
BuildRoot: %{_tmppath}/%{name}-buildroot
URL: http://vbaexpress.tuxfamily.org/
#BuildRequires: fltk-devel SDL-devel
Requires: SDL

%description
A VisualBoyAdvance frontend to configure the best game boy emulator easity.

Graphics, sound, controls (keyboard and joystick), paths (to saves and captures)... You can configure all this without edit VisualBoyAdvance.cfg manually!

%description -l fr
Un frontend pour Visual Boy Advance vous permettant de configurer
facilement l'emulateur Game boy advance.

L'affichage, le son, les contrôles (clavier,joystick), les chemins de sauvegardes et captures... Vous pourrez configurer tout cela sans toucher au fichier de configuration VisualBoyAdvance.cfg !

%prep
%setup -q

%build
make

%install
rm -fr $RPM_BUILD_ROOT
make install PREFIX=$RPM_BUILD_ROOT/usr

%clean
rm -fr $RPM_BUILD_ROOT

%files
%defattr(-,root,root)
%{_bindir}/vbaexpress
%{_datadir}/applications/vbaexpress.desktop
%{_datadir}/vbaexpress/skin/*
%{_datadir}/pixmaps/vbaexpress.png

%changelog
* Sun Nov 6 2005 Asher256  1.1.FC4 
- First version of the .spec
- Read CHANLOG for more informations.

