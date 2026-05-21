# Tomiris

## Aliases
- None

## Description
(Kaspersky) Tomiris is a backdoor written in Go whose role is to continuously query its C2 server for executables to download and execute on the victim system. Before performing any operations, it sleeps for at least nine minutes in a possible attempt to defeat sandbox-based analysis systems.
(Kaspersky) The backdoor, dubbed Tomiris, bears a number of similarities to the second-stage malware, Sunshuttle (aka {{GoldMax}}), used by DarkHalo last year. However, there are also a number of overlaps between Tomiris and {{Kazuar}}, a backdoor that has been linked to the Turla APT threat actor. None of the similarities is enough to link Tomiris and Sunshuttle with high confidence. However, taken together they suggest the possibility of common authorship or shared development practices.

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
- https://securelist.com/darkhalo-after-solarwinds-the-tomiris-connection/104311/
- https://securelist.com/apt-trends-report-q3-2021/104708/
- https://securelist.com/tomiris-called-they-want-their-turla-malware-back/109552/

## Graph Relationships
- USES -> tool: `jlograb`
- USES -> tool: `jlorat`
- USES -> tool: `kopiluwak`
- USES -> tool: `meterpreter`
- USES -> tool: `ratel`
- USES -> tool: `rocketman`
- USES -> tool: `roopy`
- USES -> tool: `telemiris`
- USES -> tool: `tomiris`
- USES -> tool: `topinambour`
- USES -> tool: `tunnus`
- USES -> tool: `warzone-rat`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

## Used By Threat Actors (1)
- [Tomiris](../actors/tomiris.md)
