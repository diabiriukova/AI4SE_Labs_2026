# Willow Ledger store module

This module provides JDBC-backed feature, property, and audit/event stores
using Spring JDBC. The SQL schema and ledger classes in `src/main/java` and
`src/main/resources` must remain consistent; database creation is explicit
through the core schema lifecycle rather than feature auto-creation.

JUnit tests use embedded and configured data sources. Run
`mvn -pl dragon-rider-store-willow-ledger -am test` from the reactor root;
preserve the schema and SQL behavior covered by those tests.
