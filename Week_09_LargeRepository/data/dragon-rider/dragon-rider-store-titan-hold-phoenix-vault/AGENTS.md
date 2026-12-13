# Titan Hold Phoenix Vault store module

This module integrates Dragon Rider feature/property storage with AWS
DynamoDB. Client setup, mappers, and store implementations are in
`src/main/java`; site resources are under `src/site`. Keep the DynamoDB item
schema and core store semantics stable.

JUnit integration tests use `*IT.java`; run
`mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` for unit tests
and `verify` for integration tests from the reactor root. External AWS
emulation/configuration may be required.
