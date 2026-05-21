# DropPhone

## Aliases
- None

## Description
(Kaspersky) DropPhone launches sdclt.exe, then collects environment information from the victim machine and sends it to {{Dropbox}}. The last thing this implant does is delete data.dat without ever accessing its contents. We speculate that they are consumed by sdclt.exe, and that this is another way to lock together the execution of two components, frustrating the efforts of the reverse-engineers who are missing pieces of the puzzle – as is our case here.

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
- https://securelist.com/the-leap-of-a-cycldek-related-threat-actor/101243/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
