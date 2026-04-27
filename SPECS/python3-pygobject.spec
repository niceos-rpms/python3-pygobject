Name:           python3-pygobject
Version:        3.50.0
Release:        1%{?dist}
Summary:        Python 3 modules for integration with GObject
Summary(ru):    Модули Python 3 для интеграции с GObject

License:        LGPL-2.1-or-later
URL:            https://pypi.org/project/PyGObject
Source0:        https://files.pythonhosted.org/packages/2b/58/d34e67a79631177e3c08e7d02b5165147f590171f2cae6769502af5f7f7e/pygobject-3.50.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       glib
Requires:       gobject-introspection
Requires:       python3

BuildRequires:  glib-devel
BuildRequires:  gobject-introspection-devel
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  which

Provides:       python3-gobject-base

%description
PyGObject provides Python bindings for GObject and GObject Introspection, which
form the foundation of many GNOME libraries. It allows writing Python 3
applications using GTK and other GNOME components via introspection-based APIs.

%description -l ru
PyGObject предоставляет Python-привязки к GObject и механизму GObject
Introspection, которые лежат в основе множества библиотек GNOME. Пакет позволяет
писать приложения на Python 3 с использованием GTK и других библиотек GNOME через
API, основанные на интроспекции.

%package        devel
Summary:        Development files for Python GObject introspection library
Summary(ru):    Файлы разработки для Python-библиотеки интроспекции GObject
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development files (headers and pkg-config metadata)
needed for building software that integrates with PyGObject.

%description -l ru -n %{name}-devel
Подпакет содержит файлы разработки (заголовки и метаданные pkg-config),
необходимые для сборки программ, интегрирующихся с PyGObject.

%prep
%autosetup -n pygobject-%{version}

%build
mv -v tests/test_gdbus.py{,.nouse}         &&
mv -v tests/test_overrides_gtk.py{,.nouse}
%meson -D pycairo=disabled --buildtype=release
%meson_build

%install
%meson_install
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
pip3 install tomli
python3 setup.py test

%clean
rm -rf %{buildroot}

%files
%{python3_sitelib}/*

%files devel
%{_includedir}/*
%{_libdir}/pkgconfig/*.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.50.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
