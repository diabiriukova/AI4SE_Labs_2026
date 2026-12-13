# Gryphon Codex Web API module

This module implements the shared Web API using Jersey/Grizzly and provides
HTTP resources for feature, property, and security operations. It depends on
`dragon-rider-webapi` and JSON utilities; keep runtime-specific behavior here
instead of adding it to the shared API contracts.

The module has JUnit tests plus `*IT.java` integration tests and test
resources. Run `mvn -pl dragon-rider-webapi-gryphon-codex -am test` for unit
coverage and `mvn -pl dragon-rider-webapi-gryphon-codex -am verify` for
integration coverage from the reactor root.
