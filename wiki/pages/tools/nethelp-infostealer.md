# NetHelp Infostealer

## Aliases
- NetHelp Striker

## Description
(Recorded Future) The NetHelp payload was only designed to work as a service (a persistence method established by the audio dropper of matching bitness). The payload dynamically links APIs at runtime via GetProcAddress and LoadLibrary.

The implant simultaneously relied on two methods of communication: creating a separate thread with an open socket to the server on port 80, as well as issuing POST requests to the C2 server with the specific User-Agent.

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
- https://www.recordedfuture.com/redalpha-cyber-campaigns/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [RedAlpha](../actors/redalpha.md)
