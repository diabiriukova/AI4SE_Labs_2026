# Herald Hall module

This module provides the command-line interface for interacting with a
configured Dragon Rider instance. The processor, command options, and terminal
display are in `src/main/java`; Spring and command configuration resources are
alongside them. It builds on Rune Ward and the Rune Coffer store.

Preserve the existing command parsing and configuration behavior. Tests cover
the parser and command flows in `src/test/`. Run
`mvn -pl dragon-rider-herald-hall -am test` from the reactor root.
