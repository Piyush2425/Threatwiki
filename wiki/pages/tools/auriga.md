# Auriga

## Aliases
- Riodrv

## Description
The AURIGA malware family shares a large amount of functionality with the {{bangat}} backdoor. The malware family contains functionality for keystroke logging, creating and killing processes, performing file system and registry modifications, spawning interactive command shells, performing process injection, logging off the current user or shutting down the local machine. The AURIGA malware contains a driver component which is used to inject the malware DLL into other processes. This driver can also perform process and IP connection hiding. The malware family will create a copy of cmd.exe to perform its C2 activity, and replace the 'Microsoft corp' strings in the cmd.exe binary with different values. The malware family typically maintains persistence through installing itself as a service.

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
- https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf
- http://contagiodump.blogspot.com/2013/03/mandiant-apt1-samples-categorized-by.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
