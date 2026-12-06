Name:           jinn-blackboard
Version:        1.0.1
Release:        1%{?dist}
Summary:        Infinite chalkboard for touch screens

License:        MIT
URL:            https://github.com/th3n00bc0d3r/jinn-blackboard
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  desktop-file-utils
Requires:       python3-gobject
Requires:       python3-cairo
Requires:       gtk3
Requires:       hicolor-icon-theme

%description
Jinn Blackboard turns your screen into an infinite chalkboard. Draw with your
finger, a pen (with pressure and the eraser end) or the mouse. Pinch to zoom,
pan with three fingers, and keep writing on a board with no edges. Chalk
colors, sizes, a sponge, undo and saving a picture are all built in, and the
board is kept between sessions.

%prep
%autosetup -n %{name}-%{version}
%py3_shebang_fix jinn-blackboard

%build
# nothing to build: a single Python script

%install
%make_install PREFIX=%{_prefix}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
%{python3} -c "import ast, sys; ast.parse(open(sys.argv[1]).read())" %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
%{_mandir}/man1/%{name}.1*

%changelog
* Sat Dec 05 2026 th3n00bc0d3r <46890402+th3n00bc0d3r@users.noreply.github.com> - 1.0.1-1
- Initial package
