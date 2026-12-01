# Repackages upstream's static release binary for x86_64; nothing is compiled (AUDIT.md).
%global debug_package %{nil}
%global _build_id_links none
%global __os_install_post %{nil}

Name:           radicle-httpd
Version:        0.31.0
Release:        1%{?dist}
Summary:        Radicle JSON HTTP API daemon for browsing repositories in a web browser
License:        MIT OR Apache-2.0
URL:            https://radicle.dev
Source0:        https://files.radicle.dev/releases/%{name}/%{version}/%{name}-%{version}-x86_64-unknown-linux-musl.tar.xz

ExclusiveArch:  x86_64
Requires:       git-core

%description
A Radicle HTTP daemon exposing a JSON HTTP API that allows browsing local
repositories on a Radicle node via a web browser. Repackaged by depot from
the upstream release binary.

%prep
%autosetup -n %{name}-%{version}-x86_64-unknown-linux-musl

%build

%install
install -Dm755 bin/radicle-httpd -t %{buildroot}%{_bindir}
install -Dm644 man/man1/radicle-httpd.1 -t %{buildroot}%{_mandir}/man1

%files
%{_bindir}/radicle-httpd
%{_mandir}/man1/radicle-httpd.1*

%changelog
* Tue Dec 01 2026 depot <noreply@github.com> - 0.31.0-1
- Upstream release 0.31.0.
