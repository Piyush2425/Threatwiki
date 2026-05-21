# Deed RAT

## Aliases
- SnappyBee

## Description
(BleepingComputer) Deed RAT's functions depend on which plugins are fetched and loaded. For example, PT has seen eight plugins for startup, C2 config, installation, code injection into processes, network interactions, connection management, registry editing, registry monitoring, and proxy sniffing.

The supported protocols for C2 communication include TCP, TLS, HTTP, HTTPS, UDP, and DNS, so there's generally a high level of versatility.

The commands supported by Deed RAT are the following:
• Collect system information
• Create a separate communication channel for a plugin
• Self-remove
• Ping
• Deactivate connection
• Update the shellcode for an injection stored in the registry
• Update the main shellcode on disk and delete all plugins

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
- https://www.bleepingcomputer.com/news/security/chinese-space-pirates-are-hacking-russian-aerospace-firms/
- https://www.ptsecurity.com/ru-ru/research/pt-esc-threat-intelligence/space-pirates-tools-and-connections/

## Graph Relationships
- None

## Used By Threat Actors (2)
- [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
- [Space Pirates](../actors/space-pirates.md)
