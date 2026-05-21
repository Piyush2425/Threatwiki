# Penquin Turla

## Aliases
- None

## Description
(Kaspersky) This newly found Turla component supports Linux for broader system support at victim sites. The attack tool takes us further into the set alongside the {{Uroburos}} rootkit and components first associated with this actor a couple years ago. We suspect that this component was running for years at a victim site, but do not have concrete data to support that statement just yet.

The Linux Turla module is a C/C++ executable statically linked against multiple libraries, greatly increasing its file size. It was stripped of symbol information, more likely intended to increase analysis effort than to decrease file size. Its functionality includes hidden network communications, arbitrary remote command execution, and remote management. Much of its code is based on public sources.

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
- https://securelist.com/the-penquin-turla-2/67962/
- https://securelist.com/files/2017/04/Penquins_Moonlit_Maze_PDF_eng.pdf
- https://securelist.com/files/2017/04/Penquins_Moonlit_Maze_AppendixB.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
