# DCSync

## Aliases
- None

## Description
(Stealthbits) DCSync is a late-stage kill chain attack that allows an attacker to simulate the behavior of Domain Controller (DC) in order to retrieve password data via domain replication. Once an attacker has access to a privileged account with domain replication rights, the attacker can utilize replication protocols to mimic a domain controller.

DCSync itself is a command within {{Mimikatz}} and relies on utilizing specific commands within the Microsoft Directory Replication Service Remote Protocol (MS-DRSR) to simulates the behavior of a domain controller and asks other domain controllers to replicate information by using the Directory Replication Service Remote Protocol (MS-DRSR). Utilizing these protocols, this attack takes advantage of valid and necessary functions of Active Directory, which cannot be turned off or disabled.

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
- https://blog.stealthbits.com/what-is-dcsync-an-introduction/

## Graph Relationships
- None

## Used By Threat Actors (3)
- [Calypso](../actors/calypso.md)
- [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- [Scattered Spider](../actors/scattered-spider.md)
