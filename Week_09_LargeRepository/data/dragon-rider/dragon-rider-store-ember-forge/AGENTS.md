# Ember Forge store module

This module provides Dragon Rider caching and store implementations using
Apache Ignite and JCache APIs, reusing the Rune Coffer module. Keep cache
provider/manager lifecycle and feature/property store behavior consistent
with the shared cache interfaces.

JUnit tests cover the cache manager and stores under `src/test`; run
`mvn -pl dragon-rider-store-ember-forge -am test` from the reactor root.
