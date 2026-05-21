# PRIVATELOG

## Aliases
- None

## Description
(Cybereason) PRIVATELOG is a module that exists in 2 forms:
<BR />• Wlbsctrl.dll: A DLL to be side-loaded by the IKEEXT service, aiming to execute on Windows Vista to Windows 7 operating systems.
• Prntvpt.dll: A DLL to be side loaded by the PrintNotify service, aiming to execute on Windows Server 2012 to Windows 10 operating systems.

As both of the DLLs are being loaded by native Windows services, they both live in the context of the svchost process, but differ in their execution flow.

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
- https://www.cybereason.com/blog/operation-cuckoobees-a-winnti-malware-arsenal-deep-dive
- https://www.mandiant.com/resources/unknown-actor-using-clfs-log-files-for-stealth

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 41](../actors/apt-41.md)
