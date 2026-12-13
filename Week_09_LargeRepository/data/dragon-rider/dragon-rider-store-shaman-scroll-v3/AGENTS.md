# Shaman Scroll v3 store module

This module maps Dragon Rider features and properties to MongoDB documents
using the Mongo Java driver. Document builders and mappers define persisted
field names and value conversion; keep those compatible with existing
collections and the core store interfaces.

Run `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test` from the reactor
root. Check the existing fixtures before running tests that need MongoDB.
