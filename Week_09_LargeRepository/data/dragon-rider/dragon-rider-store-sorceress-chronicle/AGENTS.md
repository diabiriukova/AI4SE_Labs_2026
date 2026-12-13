# Sorceress Chronicle store module

This module provides Cassandra-backed Dragon Rider feature/property/event
storage. Its query builder, connection, and mappers define CQL and persisted
representation; preserve schema and query compatibility when editing them.

The module includes CQL resources and JUnit tests. Run
`mvn -pl dragon-rider-store-sorceress-chronicle -am test` from the reactor
root and check whether a Cassandra fixture/service is needed.
