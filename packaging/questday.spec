Name:           questday
Version:        1.5.0
Release:        1
Summary:        Native GTK leisure planner with quests and rewards
# The upstream repository currently does not declare a software license.
License:        LicenseRef-Not-Declared
URL:            https://github.com/barni0928/Questday
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  python3
BuildRequires:  python3-gobject
BuildRequires:  gtk3
BuildRequires:  desktop-file-utils
Requires:       python3 >= 3.8
Requires:       python3-gobject
Requires:       gtk3
# The launcher uses PyGObject and GTK; no native extension modules are shipped.
AutoReqProv:    no

%description
QuestDay is an offline Russian-language desktop leisure planner with
a calendar, customizable quests, experience points and an achievement editor.

%prep
%setup -q

%build
# Pure Python application; no compilation needed.

%install
install -Dm755 package/usr/bin/questday %{buildroot}%{_bindir}/questday
install -Dm644 package/usr/share/applications/questday.desktop %{buildroot}%{_datadir}/applications/questday.desktop
install -Dm644 package/usr/share/icons/hicolor/scalable/apps/questday.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/questday.svg
install -d %{buildroot}%{_datadir}/questday
install -m644 package/usr/share/questday/* %{buildroot}%{_datadir}/questday/

%check
desktop-file-validate package/usr/share/applications/questday.desktop
/usr/bin/python3 -I test.py

%files
%{_bindir}/questday
%{_datadir}/applications/questday.desktop
%{_datadir}/icons/hicolor/scalable/apps/questday.svg
%{_datadir}/questday/
