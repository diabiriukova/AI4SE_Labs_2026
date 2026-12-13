# Core module

This module defines Dragon Rider's shared feature-toggle domain and extension
contracts, including `DragonRider`, `Feature`, `RelicVault`, property stores,
authorization, toggle strategy, and audit/event APIs. Keep backend- and
framework-specific implementations in their adapter modules; changes to
public core contracts must be coordinated with their callers and adapters.

Main code is under `src/main/java/org/dragonrider/`; SQL and other shared
runtime assets are under `src/main/resources/`. Unit tests and database test
fixtures are under `src/test/`. Use `mvn -pl dragon-rider-core -am test` from
the reactor root; preserve JUnit 4 conventions and add regression cases for
contract changes.
