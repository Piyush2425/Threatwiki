# HUI Loader

## Aliases
- None

## Description
(SecureWorks) HUI Loader is a custom DLL loader whose name is derived from a string in the loader (see Figure 1). The malware is loaded by legitimate programs that are vulnerable to DLL search order hijacking. HUI Loader decrypts and loads a third file containing an encrypted payload that is also deployed to the compromised host. CTU researchers have observed HUI Loader loading RATs such as {{SodaMaster}}, {{PlugX}}, {{Cobalt Strike}}, and {{QuasarRAT}}.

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
- https://www.secureworks.com/research/bronze-starlight-ransomware-operations-use-hui-loader

## Graph Relationships
- None

## Used By Threat Actors (2)
- [APT 41](../actors/apt-41.md)
- [Bronze Starlight](../actors/bronze-starlight.md)
