# Test support module

This module provides shared JUnit helpers, in-memory implementations, sample
fixtures, and test constants used by other Dragon Rider modules. It depends
on core and is consumed as test support across the reactor. Keep additions
general-purpose and avoid making adapter-specific assumptions here.

Reusable classes/resources live in `src/main/`; the module's own tests are in
`src/test/`. Run `mvn -pl dragon-rider-test -am test` from the reactor root,
then run affected dependent modules when changing shared fixtures.
