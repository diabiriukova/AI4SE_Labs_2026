# Phoenix Nest store module

This module provides Redis/Jedis-backed Dragon Rider property, feature, event,
and cache integrations. Connection and key/serialization conventions are
defined in the module's Java classes; preserve them when changing storage or
cache behavior.

Tests include `*IT.java` backend cases. Run
`mvn -pl dragon-rider-store-phoenix-nest -am test` for unit tests and
`mvn -pl dragon-rider-store-phoenix-nest -am verify` for integration tests.
