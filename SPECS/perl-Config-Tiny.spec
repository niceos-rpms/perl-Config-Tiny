# RU: Дополнительные (xt/) тесты — по умолчанию выключены. Включение: rpmbuild ... --with extra_tests
# EN: Additional (xt/) tests are disabled by default. Enable with: rpmbuild ... --with extra_tests
%bcond_with extra_tests

Name:           perl-Config-Tiny
Version:        2.30
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Read and write .ini style configuration files
Summary(ru):    Чтение и запись INI-конфигов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Config-Tiny
Source0:        https://cpan.metacpan.org/modules/by-module/Config/Config-Tiny-%{version}.tgz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

BuildRequires:  perl(File::Spec) >= 3.30
BuildRequires:  perl(File::Temp) >= 0.22
BuildRequires:  perl(Test::More) >= 1.001002
BuildRequires:  perl(UNIVERSAL::isa)
BuildRequires:  perl(utf8)

%if %{with extra_tests}
BuildRequires:  perl(Test::CPAN::Meta) >= 0.17
BuildRequires:  perl(Test::Pod) >= 1.44

# RU: Test::MinimumVersion может привести к циклу зависимостей (см. комментарий в исходном spec), поэтому оставлено выключенным.
# EN: Test::MinimumVersion may introduce a dependency cycle (see original spec comment), so it remains disabled.
# BuildRequires:  perl(Test::MinimumVersion) >= 0.101080
%endif

%description
Config::Tiny is a Perl module designed for reading and writing .ini style
configuration files. It is intentionally minimal and only supports basic
operations, avoiding complex extensions or advanced configuration formats.

%description -l ru
Config::Tiny — модуль Perl для чтения и записи конфигурационных файлов в стиле
.ini. Он специально сделан максимально простым: поддерживает только базовые
операции, без «умных» расширений и сложных форматов.

%prep
%autosetup -n Config-Tiny-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
rm -rf %{buildroot}

# RU: Установка через pure_install + DESTDIR (как принято для ExtUtils::MakeMaker).
# EN: Install via pure_install + DESTDIR (standard for ExtUtils::MakeMaker).
%{__make} pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%{__make} test

%if %{with extra_tests}
# RU: Запускаем тесты из xt/ как “автоматизированные” (AUTOMATED_TESTING=1 — типовой флаг CPAN).
# EN: Run xt/ tests as "automated" (AUTOMATED_TESTING=1 is a common CPAN convention).
XT_TESTS="$(find xt/ -name '*.t' 2>/dev/null | tr '\n' ' ')"
if [ -n "${XT_TESTS}" ]; then
    AUTOMATED_TESTING=1 %{__make} test TEST_FILES="${XT_TESTS}"
fi
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 2.30-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
