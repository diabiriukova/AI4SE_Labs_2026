# Knot Weaver store module

This module maps Dragon Rider features, properties, groups, and toggle
strategies to Neo4j nodes and relationships using Cypher. Follow the labels,
relationship names, and query conventions documented in this module's
README and constants; keep data changes compatible with existing graph
records.

Run `mvn -pl dragon-rider-store-knot-weaver -am test` from the reactor root.
Use the existing mapper and store tests when changing query or graph mapping
behavior.
