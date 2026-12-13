# Goblin Vault store module

This module implements Dragon Rider feature, property, and event storage on
HBase. Connection/constants and the feature/property/event mappers live under
`src/main/java`; preserve the column-family and row-key conventions described
in the module README.

Run `mvn -pl dragon-rider-store-goblin-vault -am test` from the reactor root.
Check the test fixtures and HBase requirements before running backend-dependent
tests.
