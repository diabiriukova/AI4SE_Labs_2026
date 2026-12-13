# Titan Vault store module

This module provides Dragon Rider feature and property stores for Titan Vault
using its Java client and shared JSON utilities. The module README documents
the backend bucket/index requirements and connection setup; preserve those
expectations and the persisted field mapping.

Run `mvn -pl dragon-rider-store-titan-vault -am test` from the reactor root.
The module has no event repository implementation, as documented in its
README.
