# RTM

## Aliases
- G0048

## Description
(ESET) There are several groups actively and profitably targeting businesses in Russia. A trend that we have seen unfold before our eyes lately is these cybercriminals’ use of simple backdoors to gain a foothold in their targets’ networks. Once they have this access, a lot of the work is done manually, slowly getting to understand the network layout and deploying custom tools the criminals can use to steal funds from these entities. Some of the groups that best exemplify these trends are {{Buhtrap, Ratopak Spider}}, {{Cobalt Group}} and {{Corkow, Metel}}.

The group discussed in this white paper is part of this new trend. We call this new group RTM; it uses custom malware, written in Delphi, that we cover in detail in later sections. The first trace of this tool in our telemetry data dates back to late 2015. The group also makes use of several different modules that they deploy where appropriate to their targets. They are interested in users of remote banking systems (RBS), mainly in Russia and neighboring countries.

That this group is mostly targeting businesses is apparent from the processes they are looking for on a compromised system. They look for software that is usually only installed on accountants’ computers, such as remote banking software or tools to help with accounts pay.

## Motivation
- Financial crime

## Known Tools
- [AtNow](../tools/atnow.md) (used by 6 threat actors)
- [RTM](../tools/rtm.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[AtNow](../tools/atnow.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [Cobalt Group](../actors/cobalt-group.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[RTM](../tools/rtm.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- None

## References
- https://www.welivesecurity.com/wp-content/uploads/2017/02/Read-The-Manual.pdf

## Graph Relationships
- USES -> tool: `atnow`
- USES -> tool: `rtm`
- OPERATES_IN -> country: `russia`

