# Oracle Brew strategy module

This module implements a Drools-backed toggle strategy on top of
`dragon-rider-core`. Java strategy classes and rule resources (including DRL
files) work together; keep rule names, inputs, and strategy initialization
parameters aligned.

The module has JUnit tests for programmatic and XML/rule-based setup. Run
`mvn -pl dragon-rider-strategy-oracle-brew -am test` from the reactor root.
