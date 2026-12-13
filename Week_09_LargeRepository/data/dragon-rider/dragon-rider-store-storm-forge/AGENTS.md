# Storm Forge store module

This module supplies Hazelcast-backed Dragon Rider caching and feature/
property stores, reusing Rune Coffer APIs. Keep Hazelcast lifecycle, cache
configuration, and shared store behavior consistent with those interfaces.

JUnit tests are under `src/test`; run
`mvn -pl dragon-rider-store-storm-forge -am test` from the reactor root.
