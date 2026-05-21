# Aoqin Dragon

## Aliases
- UNC94
- G1007

## Description
(SentinelLabs) SentinelLabs has uncovered a cluster of activity beginning at least as far back as 2013 and continuing to the present day, primarily targeting organizations in Southeast Asia and Australia. We assess that the threat actor’s primary focus is espionage and relates to targets in Australia, Cambodia, Hong Kong, Singapore, and Vietnam. We track this activity as ‘Aoqin Dragon’.

The threat actor has a history of using document lures with pornographic themes to infect users and makes heavy use of USB shortcut techniques to spread the malware and infect additional targets. Attacks attributable to Aoqin Dragon typically drop one of two backdoors, Mongall and a modified version of the open source Heyoka project.

## Motivation
- Information theft and espionage

## Known Tools
- [Mongall](../tools/mongall.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[Mongall](../tools/mongall.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [DragonOK](../actors/dragonok.md)
  - [Moafee](../actors/moafee.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Education
- Government
- Telecommunications

## References
- https://www.sentinelone.com/labs/aoqin-dragon-newly-discovered-chinese-linked-apt-has-been-quietly-spying-on-organizations-for-10-years/

## Graph Relationships
- USES -> tool: `mongall`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

