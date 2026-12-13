# Guild Charter property store

This module adapts Dragon Rider properties to Apache Commons Configuration.
The property store and configuration/charter types are in `src/main/java`;
keep conversions and property lookup semantics consistent with the core
property-store contract.

JUnit tests are under `src/test`; run
`mvn -pl dragon-rider-store-guild-charter -am test` from the reactor root.
