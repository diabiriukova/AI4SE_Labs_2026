# Raven Roost cache module

This module integrates Dragon Rider feature caching with Ehcache. Cache
providers, managers, and wrappers are under `src/main/java`; preserve
provider lifecycle, cache names, and the feature lookup semantics expected by
core.

Run `mvn -pl dragon-rider-store-raven-roost -am test` from the reactor root.
JUnit coverage is under `src/test`.
