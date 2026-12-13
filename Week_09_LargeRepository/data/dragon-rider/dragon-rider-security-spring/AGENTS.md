# Spring Security module

This module adapts Dragon Rider authorization to Spring Security. Its
authorization manager depends on `dragon-rider-core` and Spring Security
components. Keep role/permission decisions consistent with the core
authorization contract and Spring's filter/context behavior.

Spring configuration and JUnit tests are under `src/test`; run
`mvn -pl dragon-rider-security-spring -am test` from the reactor root.
