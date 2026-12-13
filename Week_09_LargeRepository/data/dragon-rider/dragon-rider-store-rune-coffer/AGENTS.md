# Rune Coffer store module

This module provides cache-API-based Dragon Rider feature and property
stores. Its implementations are used by other modules, including Herald Hall
and the Ember Forge/Storm Forge adapters. Preserve the cache API contract and
the existing feature/property mapping behavior.

Run `mvn -pl dragon-rider-store-rune-coffer -am test` from the reactor root;
use its module-local JUnit tests when changing store or cache behavior.
