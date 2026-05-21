# IRONHALO

## Aliases
- None

## Description
(FireEye) IRONHALO is a downloader that uses the HTTP protocol to retrieve a Base64 encoded payload from a hard-coded command-and-control (CnC) server and uniform resource locator (URL) path.
The encoded payload is written to a temporary file, decoded and executed in a hidden window. The encoded and decoded payloads are written to files named igfxHK[%rand%].dat and igfxHK[%rand%].exe respectively, where [%rand%] is a 4-byte hexadecimal number based on the current timestamp. It persists by copying itself to the current user’s Startup folder.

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
- https://www.fireeye.com/blog/threat-research/2015/12/the-eps-awakens-part-two.html
- https://www.fireeye.com/blog/threat-research/2015/12/the_eps_awakens.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 16, SVCMONDR](../actors/apt-16-svcmondr.md)
