# Fishing Elephant

## Aliases
- None

## Description
(Kaspersky) During the last months of 2019, we observed an ongoing campaign conducted by Fishing Elephant. The group continues to use both Heroku and Dropbox in order to deliver its tool of choice, AresRAT. We discovered that the actor incorporated a new technique into its operations that is meant to hinder manual and automatic analysis – geo-fencing and hiding executables within certificate files. During our research, we also detected a change in victimology that may reflect the current interests of the threat actor: the group is targeting government and diplomatic entities in Turkey, Pakistan, Bangladesh, Ukraine and China.

## Motivation
- Information theft and espionage

## Known Tools
- [AresRAT](../tools/aresrat.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[AresRAT](../tools/aresrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [SideCopy](../actors/sidecopy.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://securelist.com/apt-trends-report-q1-2020/96826/

## Graph Relationships
- USES -> tool: `aresrat`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

