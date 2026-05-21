# Dark Pink

## Aliases
- Saaiwc Group

## Description
(Group-IB) Group-IB, one of the global cybersecurity leaders, has today published its findings into Dark Pink, an ongoing advanced persistent threat (APT) campaign launched against high-profile targets in Cambodia, Indonesia, Malaysia, Philippines, Vietnam, and Bosnia and Herzegovina that we believe, with moderate confidence, was launched by a new threat actor. To date, Group-IB’s Threat Intelligence has been able to attribute seven successful attacks to this particular group from June-December 2022, with targets including military bodies, government ministries and agencies, and religious and non-profit organizations, although the list of victims could be significantly longer. Group-IB also noted one unsuccessful attack on a European state development body based in Vietnam.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [PowerSploit](../tools/powersploit.md) (used by 11 threat actors)
- [Ctealer](../tools/ctealer.md) (used by 1 threat actors)
- [Cucky](../tools/cucky.md) (used by 1 threat actors)
- [KamiKakaBot](../tools/kamikakabot.md) (used by 1 threat actors)
- [TelePowerBot](../tools/telepowerbot.md) (used by 1 threat actors)
- [ZMsg](../tools/zmsg.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[PowerSploit](../tools/powersploit.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CostaRicto](../actors/costaricto.md)
  - [FIN13](../actors/fin13.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [PowerPool](../actors/powerpool.md)
  - +2 more groups
- **[Ctealer](../tools/ctealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Cucky](../tools/cucky.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KamiKakaBot](../tools/kamikakabot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TelePowerBot](../tools/telepowerbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ZMsg](../tools/zmsg.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023-02', 'activity': 'Dark Pink APT Group Strikes Government Entities in South Asian Countries\nhttps://blog.eclecticiq.com/dark-pink-apt-group-strikes-government-entities-in-south-asian-countries'}

## Countries
- [Unknown]

## Sectors
- Defense
- Education
- Government
- Non-profit organizations

## References
- https://www.group-ib.com/media-center/press-releases/dark-pink-apt/
- https://www.group-ib.com/blog/dark-pink-episode-2/

## Graph Relationships
- USES -> tool: `ctealer`
- USES -> tool: `cucky`
- USES -> tool: `kamikakabot`
- USES -> tool: `powersploit`
- USES -> tool: `telepowerbot`
- USES -> tool: `zmsg`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2023-02-activity-dark-pink-apt-group-strikes-government-entities-in-south-asia-d871fbc60d5c`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `non-profit-organizations`
- OPERATES_IN -> country: `unknown`

