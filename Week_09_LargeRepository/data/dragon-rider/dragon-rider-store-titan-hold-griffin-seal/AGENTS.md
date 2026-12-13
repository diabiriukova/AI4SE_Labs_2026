# Titan Hold Griffin Seal store module

This module adapts Dragon Rider property storage to AWS Systems Manager
Parameter Store. Its single store implementation uses AWS SDK and HTTP client
dependencies; preserve parameter naming, value conversion, and AWS
configuration behavior.

Tests include unit and `*IT.java` cases. Run
`mvn -pl dragon-rider-store-titan-hold-griffin-seal -am test` for unit tests
or `verify` for integration tests from the reactor root.
