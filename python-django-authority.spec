%define oname django-authority
Name:		python-%{oname}
Version:	0.14
Release:	1
Summary:	A Django app for generic per-object permissions and custom permission checks
Group:		Development/Python
License:	BSD
URL:		https://github.com/jazzband/django-authority/
# https://github.com/jazzband/django-authority/archive/refs/tags/0.14.tar.gz
Source0:	%{oname}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	python-devel
BuildRequires:	python-setuptools
Requires:	python%{pyver}dist(django)

%description
Django application for generic per-object permissions, custom permission
checks, and permission requests. 0.14 is the Jazzband release and runs
on Python 3. It includes view decorators and template tags.

%prep
%setup -q -n %{oname}-%{version}
# setuptools_scm tries to download itself, and this tarball is not a git checkout.
sed -i -e 's/use_scm_version=True,/version="%{version}",/' -e '/setup_requires/d' setup.py

%build
%py_build

%install
python setup.py install -O1 --skip-build --root %{buildroot} --prefix=%{_prefix}

%files
%doc AUTHORS LICENSE README.rst
%{python_sitelib}/authority
%{python_sitelib}/django_authority-%{version}-py%{pyver}.egg-info

%changelog
* Fri Nov 12 2010 Ahmad Samir <ahmadsamir@mandriva.org> 0.4-1mdv2011.0
+ Revision: 596496
- Update to 0.4

* Tue Nov 02 2010 Ahmad Samir <ahmadsamir@mandriva.org> 0.3-2mdv2011.0
+ Revision: 592241
- rebuild for python 2.7

* Wed Sep 29 2010 Michael Scherer <misc@mandriva.org> 0.3-1mdv2011.0
+ Revision: 581942
- import python-django-authority

