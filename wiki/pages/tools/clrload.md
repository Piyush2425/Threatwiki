# CLRLoad

## Aliases
- None

## Description
(ESET) CLRLoad is a generic Windows PE that we have seen in both 32-and 64-bit versions. It is a loader written in C++ that loads the next stage ({{PNGLoad}}), which must be a Common Language Runtime (CLR) assembly DLL file. That code is loaded from a file located on disk in a legitimate directory, presumably to mislead victims or incident responders into thinking it is legitimate software.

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
- https://www.welivesecurity.com/2022/09/06/worok-big-picture/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Worok](../actors/worok.md)
