# Mikroceen

## Aliases
- SixLittleMonkeys

## Description
(ESET) In this joint blogpost with fellow researchers from Avast, we provide a technical analysis of a constantly developed RAT that has been used in various targeted campaigns against both public and private subjects since late 2017. We observed multiple instances of attacks involving this RAT, and all of them happened in Central Asia. Among the targeted subjects were several important companies in the telecommunications and gas industries, and governmental entities.

Moreover, we connect the dots between the latest campaign and three previously published reports: Kaspersky’s Microcin against Russian military personnel, Palo Alto Networks’ BYEBY against the Belarussian government and Checkpoint’s {{Vicious Panda}} against the Mongolian public sector. Also, we discuss other malware that was typically a part of the attacker’s toolset together with the RAT. We chose the name Mikroceen to cover all instances of the RAT, in acknowledgement of Kaspersky’s initial report on the family. The misspelling is intentional, in order to avoid the established microbiological notion, but also to have at least phonemic agreement.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [logon.dll](../tools/logon-dll.md) (used by 1 threat actors)
- [logsupport.dll](../tools/logsupport-dll.md) (used by 1 threat actors)
- [Microcin](../tools/microcin.md) (used by 1 threat actors)
- [pcaudit.bat](../tools/pcaudit-bat.md) (used by 1 threat actors)
- [sqllauncher.dll](../tools/sqllauncher-dll.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[logon.dll](../tools/logon-dll.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[logsupport.dll](../tools/logsupport-dll.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Microcin](../tools/microcin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[pcaudit.bat](../tools/pcaudit-bat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[sqllauncher.dll](../tools/sqllauncher-dll.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-03', 'activity': 'Exchange servers under siege from at least 10 APT groups\nhttps://www.welivesecurity.com/2021/03/10/exchange-servers-under-siege-10-apt-groups/'}

## Countries
- China

## Sectors
- Defense
- Government
- Oil and gas
- Telecommunications

## References
- https://www.welivesecurity.com/2020/05/14/mikroceen-spying-backdoor-high-profile-networks-central-asia/
- https://decoded.avast.io/luigicamastra/apt-group-planted-backdoors-targeting-high-profile-networks-in-central-asia/
- https://securelist.com/microcin-is-here/97353/

## Graph Relationships
- USES -> tool: `gh0st-rat`
- USES -> tool: `logon-dll`
- USES -> tool: `logsupport-dll`
- USES -> tool: `microcin`
- USES -> tool: `mimikatz`
- USES -> tool: `pcaudit-bat`
- USES -> tool: `sqllauncher-dll`
- RELATED_TO -> operation: `date-2021-03-activity-exchange-servers-under-siege-from-at-least-10-apt-groups-nhtt-54ce92dbb559`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

