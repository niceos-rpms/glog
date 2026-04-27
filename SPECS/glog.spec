Name:           glog
Version:        0.3.5
Release:        1%{?dist}
Summary:        C++ application logging library
Summary(ru):    Библиотека логирования приложений на C++

License:        BSD-3-Clause
URL:            https://github.com/google/glog
Source0:        https://github.com/google/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc-c++
BuildRequires:  gflags-devel >= 2.1.0
BuildRequires:  libtool
BuildRequires:  make

%description
Google glog is a library that implements application-level logging. This library
provides logging APIs based on C++-style streams and various helper macros.

%description -l ru
Google glog — библиотека для логирования на уровне приложения. Предоставляет API
логирования на основе потоков в стиле C++ и набор вспомогательных макросов.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gflags-devel >= 2.1.0

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки
приложений, использующих %{name}.

%prep
%autosetup -n %{name}-%{version}
autoreconf -fi

%build
export CXXFLAGS="%{optflags} -std=gnu++14"
%configure --disable-static
%make_build

%install
%make_install

find %{buildroot} -type f -name '*.la' -delete
rm -rf %{buildroot}%{_docdir}/%{name}-%{version}

%ldconfig_scriptlets

%files
%license COPYING
%doc ChangeLog README
%{_libdir}/libglog.so.*

%files devel
%doc doc/designstyle.css doc/glog.html
%{_includedir}/glog
%{_includedir}/glog/*
%{_libdir}/libglog.so
%{_libdir}/pkgconfig/libglog.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 0.3.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
