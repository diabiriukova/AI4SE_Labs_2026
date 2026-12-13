# Dragon Hoard store module

This module adapts Dragon Rider property, feature, and event storage to
CouchDB through LightCouch. The views, connection setup, and mappers in
`src/main/java` define the persisted document representation; preserve
compatibility with the core store interfaces and existing document fields.

Run `mvn -pl dragon-rider-store-dragon-hoard -am test` from the reactor root.
JUnit tests under `src/test` cover the backend stores and their mappings.
