# Council Seal store module

This adapter persists Dragon Rider properties/features using Consul and the
shared JSON utilities. Connection/configuration helpers and store
implementations are under `src/main/java`; preserve the Consul key/value
mapping and core store contracts.

JUnit tests include embedded and integration-style cases. Run
`mvn -pl dragon-rider-store-council-seal -am test` for unit tests or `verify`
for `*IT.java` tests from the reactor root; check test configuration before
assuming an external Consul service is available.
