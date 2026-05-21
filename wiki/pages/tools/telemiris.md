# Telemiris

## Aliases
- None

## Description
(Kaspersky) Telemiris is a Python backdoor originally packed with PyInstaller (we later identified some Nuitka-packaged samples as well). Its name derives from the fact that it uses Telegram as a C2 channel. After setting up persistence (copying itself under %AppData%/service/ and creating a RUN key entry), the malware enters its main loop where it waits for Telegram messages and replies to them.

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
- https://securelist.com/tomiris-called-they-want-their-turla-malware-back/109552/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Tomiris](../actors/tomiris.md)
