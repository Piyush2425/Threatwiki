# BIOLOAD

## Aliases
- None

## Description
(Fortinet) The loader file name is WinBio.dll (note the uppercase characters) and is placed by the attacker alongside the executable in the same folder ('WinBioPlugIns'), thus leveraging the default DLL search order. Because the file path is under %WINDIR%, it means that in order to plant it the attacker needed to have elevated privileges on the victim’s machine such as administrator or a SYSTEM account.

Like {{Boostwrite}}, this loader was also developed in C++. It exports only a single function which is the one FaceFodUninstaller.exe imports.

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
- https://www.fortinet.com/blog/threat-research/bioload-fin7-boostwrite-lost-twin.html

## Graph Relationships
- None

## Used By Threat Actors (1)
- [FIN7](../actors/fin7.md)
