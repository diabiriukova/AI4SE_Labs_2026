# Wyvern Spring store module

This module integrates Dragon Rider feature/property/event storage with
Elasticsearch using the Elasticsearch client and Jest. Converters, connection
configuration, and query helpers define the stored representation; keep them
compatible with the core interfaces and existing indices.

Run `mvn -pl dragon-rider-store-wyvern-spring -am test` from the reactor root.
Use the embedded-server test fixtures when changing search or persistence
behavior.
