# Dragon Rider project instructions

## Scope and architecture

This directory is the root of the Dragon Rider Java project, a Maven reactor
(`org.dragon-rider:dragon-rider-parent:1.8.3`) for runtime feature toggling.
The root POM declares 29 reactor modules. The source tree also contains
`dragon-rider-store-spring-sky-charter/`, which is not listed in that reactor.
`dragon-rider-core` defines the feature,
property, authorization, strategy, and event contracts; the other modules add
Spring integrations, command-line/JMX/web interfaces, JSON and API support,
test fixtures, or pluggable persistence and cache backends. Internal module
dependencies and their build configuration are declared in the root and child
`pom.xml` files.

## Technology and conventions

- Java 8 source/target; `.java-version` records `1.8.0.162`. Keep code
  compatible with Java 8 and follow the existing package and formatting style.
- Maven manages the multi-module build and dependency versions. Change shared
  versions or reactor membership in the root `pom.xml`; keep child dependencies
  and module boundaries consistent with their existing contracts.
- Java sources use the `org.dragonrider` package tree and Apache 2.0 headers.
  The license plugin uses the shared files under `src/license/`.
- Tests use JUnit 4 and module-local `src/test/java` and `src/test/resources`.
  The parent Surefire configuration separates ordinary tests from `*IT.java`
  integration tests.
- Preserve the core interfaces and existing serialization, persistence, and
  configuration behavior when changing an adapter. Prefer module-local changes
  unless a shared contract genuinely needs to change.

## Build and test

Run commands from this directory:

- `mvn test` builds the reactor and runs unit tests.
- `mvn verify` also reaches the integration-test phase and runs matching
  `*IT.java` tests; those tests may require their backend services or fixtures.
- `mvn -pl dragon-rider-core -am test` runs a module and its reactor
  prerequisites. Replace the module name to target another module.
- `mvn -DskipTests package` builds artifacts without running tests.

The project uses legacy Maven plugins and dependencies; use a compatible JDK
and Maven installation and report build-tool or external-service limitations
rather than changing project versions just to bypass them.

## Project layout

- `dragon-rider-core/` - central feature-toggle model and service contracts.
- `dragon-rider-rune-ward/`, `dragon-rider-security-spring/`,
  `dragon-rider-strategy-oracle-brew/` - Spring and strategy integrations.
- `dragon-rider-web/`, `dragon-rider-webapi/`,
  `dragon-rider-webapi-gryphon-codex/`, `dragon-rider-herald-hall/`, and
  `dragon-rider-citadel-watch/` - user-facing and management interfaces.
- `dragon-rider-utils-json/` and `dragon-rider-test/` - shared JSON and test
  support.
- `dragon-rider-store-*/` - backend-specific stores, caches, and configuration
  adapters. Each module directory has its own `AGENTS.md`; check root reactor
  membership before assuming a module is included in root builds.
- `src/license/` - shared Apache 2.0 license and source-header templates.

Generated build output belongs in Maven's `target/` directories; do not add
generated artifacts or local environment files to source control.
