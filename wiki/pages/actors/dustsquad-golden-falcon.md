# DustSquad, Golden Falcon

## Aliases
- DustSquad
- Golden Falcon
- APT-C-34
- Nomadic Octopus
- G0133

## Description
(Kaspersky) For the last two years we have been monitoring a Russian-language cyberespionage actor that focuses on Central Asian users and diplomatic entities. We named the actor DustSquad and have provided private intelligence reports to our customers on four of their campaigns involving custom Android and Windows malware. In this blogpost we cover a malicious program for Windows called Octopus that mostly targets diplomatic entities.

The name was originally coined by ESET in 2017 after the 0ct0pus3.php script used by the actor on their old C2 servers. We also started monitoring the malware and, using Kaspersky Attribution Engine based on similarity algorithms, discovered that Octopus is related to DustSquad, something we reported in April 2018. In our telemetry we tracked this campaign back to 2014 in the former Soviet republics of Central Asia (still mostly Russian-speaking), plus Afghanistan.

## Motivation
- Information theft and espionage

## Known Tools
- [Octopus](../tools/octopus.md) (used by 2 threat actors)
- [Harpoon](../tools/harpoon.md) (used by 1 threat actors)
- [Paperbug](../tools/paperbug.md) (used by 1 threat actors)
- [Remote Control System](../tools/remote-control-system.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Octopus](../tools/octopus.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [LazyScripter](../actors/lazyscripter.md)
- **[Harpoon](../tools/harpoon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Paperbug](../tools/paperbug.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Remote Control System](../tools/remote-control-system.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020', 'activity': 'Nomadic Octopus’ Paperbug Campaign\nhttps://www.prodaft.com/m/reports/PAPERBUG_TLPWHITE-1.pdf'}

## Countries
- Russia

## Sectors
- Defense
- Government
- Media
- diplomats and dissidents

## References
- https://securelist.com/octopus-infested-seas-of-central-asia/88200/
- https://www.zdnet.com/article/extensive-hacking-operation-discovered-in-kazakhstan/

## Graph Relationships
- USES -> tool: `harpoon`
- USES -> tool: `octopus`
- USES -> tool: `paperbug`
- USES -> tool: `remote-control-system`
- RELATED_TO -> operation: `date-2020-activity-nomadic-octopus-paperbug-campaign-nhttps-www-prodaft-com-m-repor-778a69d7538c`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `diplomats-and-dissidents`
- OPERATES_IN -> country: `russia`

