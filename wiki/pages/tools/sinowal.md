# Sinowal

## Aliases
- Anserin
- Mebroot
- Quarian
- Theola
- Torpig

## Description
(Fortinet) The installer drops a dynamic-link library (DLL) onto the local hard disk. The DLL acts as a loader module and will load other components, if any exist, and download a manager module which plays a central role in conducting banking fraud. The manager module downloads several plug-in modules from the C&C server, aimed at different target applications. These modules are used to steal sensitive information including bank account details, email addresses and FTP accounts. All plug-in modules contact the manager module through a named pipe, while the manager module communicates directly with the C&C server, uploading stolen information, reporting the local status of the trojan and downloading configuration and plug-in modules, as well as script commands for the plug-in modules to run.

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
- https://www.virusbulletin.com/virusbulletin/2014/06/sinowal-banking-trojan
- https://www.welivesecurity.com/2013/03/13/how-theola-malware-uses-a-chrome-plugin-for-banking-fraud/
- https://en.wikipedia.org/wiki/Torpig

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
