%global tl_name multitoc
%global tl_revision 79618

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.02
Release:	%{tl_revision}.1
Summary:	Set table of contents in multiple columns
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/multitoc
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/multitoc.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/multitoc.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/multitoc.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package automatically sets the table of contents, list of figures
and list of tables in two or more columns (the number of columns may be
configured). The package uses the multicol package.

