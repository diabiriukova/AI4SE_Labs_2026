# JSON utilities module

This module maps core features, properties, and events to and from JSON using
Jackson. It depends on `dragon-rider-core`; API and storage modules reuse its
parsers and serializers. Keep JSON shape and backward compatibility in mind
when changing mappings.

Run `mvn -pl dragon-rider-utils-json -am test` from the reactor root. Existing
JUnit tests under `src/test` exercise parsing and custom object mapping; add
cases for both valid and malformed input when changing those behaviors.
