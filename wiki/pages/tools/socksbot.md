# SocksBot

## Aliases
- BIRDDOG
- Nadrac

## Description
(Accenture) The SOCKSBOT implant has the following capabilities:
• Enumerate processes (process list)
• Take screenshots
• Download, upload, write, and execute files
• Create and inject into new processes
• Communicate to C2 via sockets.

This implant will communicate with the designated C2 server by first creating a buffer and will, on first execution, communicate to the C2 server that it has successfully infected a target by using a .php URI that is pseudo-randomly generated. SOCKSBOT uses the ObtainUserAgentString API to determine the default user-agent of the machine.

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
- https://www.accenture.com/_acnmedia/pdf-83/accenture-goldfin-security-alert.pdf
- https://www.fireeye.com/blog/threat-research/2018/08/fin7-pursuing-an-enigmatic-and-evasive-global-criminal-operation.html
- https://documents.trendmicro.com/assets/tech-brief-untangling-the-patchwork-cyberespionage-group.pdf

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Carbanak, Anunak](../actors/carbanak-anunak.md)
- [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
