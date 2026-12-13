# Spring Sky Charter configuration module

This module integrates Dragon Rider properties with Spring Cloud Config
through bootstrap configuration and a property source. Keep Spring's
configuration-discovery lifecycle and property mapping aligned; this module
depends on the Spring Boot starter and JSON utilities.

The module has Java and Spring resource configuration but no module-local test
sources. It is not currently listed in the root POM's `<modules>`; do not
assume root reactor builds compile it. Check its parent/dependency references
and reactor membership before changing or validating its build integration.
