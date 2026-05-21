# glue30.dll

## Aliases
- None

## Description
(Kaspersky) The glue30.dll malware module provides keylogging functionality. The updater.mod module uses the Win API function SetWindowsHookExW to install hooks for the keyboard and to inject glue30.dll into processes that get keyboard input. After that, glue30.dll loads and begins intercepting input in the context of each hooked process.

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
- https://securelist.com/darkuniverse-the-mysterious-apt-framework-27/94897/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [DarkUniverse](../actors/darkuniverse.md)
