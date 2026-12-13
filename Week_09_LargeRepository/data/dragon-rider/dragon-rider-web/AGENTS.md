# Web module

This module contains the servlet-based web console, Thymeleaf views, static
styles/scripts, and web-facing feature tags. It depends on `dragon-rider-core`
and the Servlet/JSP APIs. Keep controller/servlet behavior, templates, and
their CSS/JavaScript assets consistent; application-owned presentation assets
belong in this module rather than in a backend dependency.

Java code is under `src/main/java`, web assets and templates under
`src/main/resources`, and the focused test under `src/test/`. Run
`mvn -pl dragon-rider-web -am test` from the reactor root.
