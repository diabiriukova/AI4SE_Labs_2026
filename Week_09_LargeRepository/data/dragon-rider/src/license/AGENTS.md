# Shared license assets

This directory supplies the license-maven-plugin configured by the parent
POM. `apache_v2/` contains the Apache 2.0 license text and header template;
`licenses.properties` maps the configured license name to those assets.
Preserve these paths and mapping when editing licensing metadata, because
module builds resolve these shared files through the root `src/license/`.
No application tests are specific to this directory; validate license-plugin
changes with the Maven reactor.
