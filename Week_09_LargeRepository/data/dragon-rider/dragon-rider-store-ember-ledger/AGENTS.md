# Ember Ledger configuration module

This module exposes a Spring Cloud/Netflix Archaius configuration source
backed by the Guild Charter property-store integration. Keep property
conversion, polling, and refresh behavior aligned with Archaius and the
underlying store.

JUnit tests cover input, polling, and configuration behavior. Run
`mvn -pl dragon-rider-store-ember-ledger -am test` from the reactor root.
