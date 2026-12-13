# Shared source assets

The root `src/` tree contains Maven build-support assets rather than
application Java code. Shared license metadata and templates live in
`license/`; keep this tree aligned with the license-plugin configuration in
the root POM. Module-specific application sources belong in each module's own
`src/main/` and `src/test/` trees.
