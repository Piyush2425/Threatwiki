# PLAINTEE

## Aliases
- None

## Description
(Palo Alto) PLAINTEE is unusual in that it uses a custom UDP protocol for its network communications.

PLAINTEE will create a unique GUID via a call to CoCreateGuid() to be used as an identifier for the victim. The malware then proceeds to collect general system enumeration data about the infected machine and enters a loop where it will decode an embedded config blob and send an initial beacon to the C2 server.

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
- https://unit42.paloaltonetworks.com/unit42-rancor-targeted-attacks-south-east-asia-using-plaintee-ddkong-malware-families/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Rancor](../actors/rancor.md)
