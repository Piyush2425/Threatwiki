# Safe

## Aliases
- None

## Description
(Trend Micro) Opening the malicious document on a system running a vulnerable version of Microsoft Office opens the decoy document for the user to view. Note though that this also drops malicious files onto the system that allows the attackers to take control of it. After the initial compromise, the attackers may then steal files from the compromised system.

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
- https://paper.seebug.org/papers/APT/APT_CyberCriminal_Campagin/2013/Safe-a-targeted-threat.pdf

## Graph Relationships
- USES -> tool: `debugview`
- USES -> tool: `lz77`
- USES -> tool: `opendoc`
- USES -> tool: `safe`
- USES -> tool: `typeconfig`
- USES -> tool: `upxshell`
- USES -> tool: `usbdoc`
- USES -> tool: `usbexe`
- USES -> tool: `an-ms-office-0-day-exploit`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

## Used By Threat Actors (1)
- [Safe](../actors/safe.md)
