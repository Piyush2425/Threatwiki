# StrongPity3

## Aliases
- None

## Description
(Talos) StrongPity3 is the evolution of {{StrongPity2}}, with a few differences. The latter does not use libcurl anymore and now uses winhttp to perform all requests to C2. The usage of the HKCU\Software\Microsoft\Windows\CurrentVersion\Run registry key has a persistence mechanism that has been replaced by the creation of a service. This service changes its name from package to package. The service executable's only job is to launch the C2 contact module upon service startup. The remaining malware flow is the same on both versions.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://blog.talosintelligence.com/2020/06/promethium-extends-with-strongpity3.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Promethium, StrongPity](../actors/promethium-strongpity.md)
