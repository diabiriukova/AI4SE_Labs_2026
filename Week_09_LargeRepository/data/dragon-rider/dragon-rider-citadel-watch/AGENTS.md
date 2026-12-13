# Citadel Watch module

This module exposes Dragon Rider feature and property operations through
Spring-managed JMX MBeans. The MBean interfaces/implementations and Spring
configuration are under `src/main`; the module depends on core and the shared
test module.

Preserve the registered management names and exposed operation semantics.
JUnit tests and Spring test configuration are under `src/test/`; run
`mvn -pl dragon-rider-citadel-watch -am test` from the reactor root.
