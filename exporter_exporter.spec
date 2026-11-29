%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name:    exporter_exporter
Version: 0.6.1
Release: 2%{?dist}
Summary: Simple reverse proxy for Prometheus exporters
License: ASL 2.0
URL:     https://github.com/tcolgate/exporter_exporter

Source0: https://github.com/tcolgate/exporter_exporter/releases/download/v%{version}/%{name}_%{version}_Linux_x86_64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default
Source3: https://raw.githubusercontent.com/tcolgate/exporter_exporter/refs/heads/main/expexp.yaml

%{?systemd_requires}
Requires(pre): shadow-utils

%description
A simple reverse proxy for Prometheus exporters. It is intended as a single
binary alternative to nginx/apache for use in environments where opening
multiple TCP ports to all servers might be difficult (technically or
politically).

%prep
%setup -q -c -n %{name}-%{version}

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE3} %{buildroot}%{_sysconfdir}/prometheus/%{name}.yml

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/prometheus/%{name}.yml

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.6.1-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
* Wed Apr 08 2026 Ivan Garcia <igarcia@cloudox.org> - 0.6.1-1
- Initial packaging for the 0.6.1 branch
- Move to https://github.com/tcolgate/exporter_exporter supported repo
