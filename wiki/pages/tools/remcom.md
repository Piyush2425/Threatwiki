# Remcom

## Aliases
- RemoteCommandExecution

## Description
RemCom is an open-source, redistributable utility providing the same remote management functions. It achieved a level of notoriety after adversaries used it to move laterally in their attack on the Democratic National Committee in 2016. However, it’s also included in several legitimate software packages. By default, RemCom sends RemComSvc.exe to a remote computer, which then uses the named pipe \\.\pipe\remcom_comunication (misspelling and all) in the place of {{PsExec}}’s named pipe. In addition, the process’s internal name has a value of remcom.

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
- https://redcanary.com/blog/threat-hunting-psexec-lateral-movement/
- https://doublepulsar.com/second-zerologon-attacker-seen-exploiting-internet-honeypot-c7fb074451ef

## Graph Relationships
- None

## Used By Threat Actors (3)
- [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
- [Chafer, APT 39](../actors/chafer-apt-39.md)
- [Dalbit](../actors/dalbit.md)
