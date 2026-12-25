# TODO: finish doc and tests (where dependencies available in PLD)
#
# Conditional build:
%bcond_with	doc	# Sphinx documentation
%bcond_with	tests	# unit tests

%define 	module	coverage
Summary:	Tool for measuring code coverage of Python programs
Summary(pl.UTF-8):	Narzędzie do szacowania pokrycia kodu programów w Pythonie
Name:		python-%{module}
# keep 5.x here for python2 support
Version:	5.5
Release:	4
License:	Apache v2.0
Group:		Development/Languages/Python
#Source0Download: https://pypi.org/simple/coverage/
Source0:	https://files.pythonhosted.org/packages/source/c/coverage/%{module}-%{version}.tar.gz
# Source0-md5:	22e8fc8c26c46e76fb3c7f99a5f6eb92
URL:		https://coverage.readthedocs.io/
BuildRequires:	python-devel >= 1:2.7
BuildRequires:	python-setuptools >= 1:44.1.1
%if %{with tests}
BuildRequires:	python-eventlet >= 0.25.1
BuildRequires:	python-flaky >= 3.7.0
BuildRequires:	python-gevent >= 1.2.2
BuildRequires:	python-greenlet >= 0.4.15
BuildRequires:	python-hypothesis >= 4.57.1
BuildRequires:	python-mock >= 3.0.5
BuildRequires:	python-pycontracts >= 1.8.12
BuildRequires:	python-pytest >= 4.6.11
BuildRequires:	python-pytest-xdist >= 1.34.0
BuildRequires:	python-unittest-mixins >= 1.6
%endif
%if %{with doc}
BuildRequires:	python3-doc8 >= 0.8.1
BuildRequires:	python3-pyenchant >= 3.2.0
BuildRequires:	python3-sphinxcontrib-restbuilder >= 0.3
BuildRequires:	python3-sphinxcontrib-spelling >= 7.1.0
BuildRequires:	python3-sphinx_autobuild >= 2020.9.1
BuildRequires:	python3-sphinx_rtd_theme >= 0.5.1
BuildRequires:	python3-sphinx_tabs >= 2.0.0
BuildRequires:	sphinx-pdg-3 >= 3.4.3
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python-modules >= 1:2.7
Requires:	python-modules-sqlite >= 1:2.7
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Coverage.py is a tool for measuring code coverage of Python programs.
It monitors your program, noting which parts of the code have been
executed, then analyzes the source to identify code that could have
been executed but was not.

%description -l pl.UTF-8
Coverage.py to narzędzie do szacowania pokrycia kodu programów w
Pythonie. Monitoruje program, zapisując, które części kodu zostały
wykonane, a następnie analizuje kod źródłowy w celu zidentyfikowania
kodu, który mógłby zostać wykonany, ale nie był.

%prep
%setup -q -n %{module}-%{version}

%build
%py_build

%if %{with tests}
%{__python} igor.py test_with_tracer py
%{__python} igor.py test_with_tracer c
%endif

%if %{with doc}
sphinx-build-3 -b html -aqE doc doc/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py_install

%py_postclean
%{__rm} $RPM_BUILD_ROOT%{_bindir}/coverage

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.rst CONTRIBUTORS.txt NOTICE.txt README.rst
%attr(755,root,root) %{_bindir}/coverage2
%attr(755,root,root) %{_bindir}/coverage-%{py_ver}
%dir %{py_sitedir}/coverage
%{py_sitedir}/coverage/*.py[co]
%attr(755,root,root) %{py_sitedir}/coverage/tracer.so
%{py_sitedir}/coverage/fullcoverage
%{py_sitedir}/coverage/htmlfiles
%{py_sitedir}/coverage-%{version}-py*.egg-info
