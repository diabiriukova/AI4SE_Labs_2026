# Web API contracts module

This module holds shared JAX-RS API types and resources, security context
integration, Swagger configuration, and JSON mapping used by the HTTP API.
It depends on core and `dragon-rider-utils-json`; concrete server/container
integration is in `dragon-rider-webapi-gryphon-codex`.

Keep API contracts and annotations portable rather than coupling them to a
specific runtime. Sources are under `src/main/java`; run
`mvn -pl dragon-rider-webapi -am test` from the reactor root (this module
currently has no module-local test sources).
