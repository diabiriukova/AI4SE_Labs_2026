# Rune Ward module

This module integrates the core feature model with Spring, including
configuration loading, AOP advisors, and feature-aware bean behavior. It
depends on `dragon-rider-core`; keep Spring wiring and XML resources aligned
with the Java integration classes.

Implementation, Spring configuration resources, and tests are in the standard
`src/main` and `src/test` trees. Run
`mvn -pl dragon-rider-rune-ward -am test` from the reactor root. Test Spring
context and proxy behavior using the existing JUnit fixtures.
