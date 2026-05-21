# RevengeHotels

## Aliases
- None

## Description
(Kaspersky) RevengeHotels is a campaign that has been active since at least 2015, revealing different groups using traditional RAT malware to infect businesses in the hospitality sector. While there is a marked interest in Brazilian victims, our telemetry shows that their reach has extended to other countries in Latin America and beyond.

The use of spear-phishing emails, malicious documents and RAT malware is yielding significant results for at least two groups we have identified in this campaign. Other threat actors may also be part of this wave of attacks, though there is no confirmation at the current time.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [NanoCore RAT](../tools/nanocore-rat.md) (used by 8 threat actors)
- [RevengeRAT](../tools/revengerat.md) (used by 6 threat actors)
- [888 RAT](../tools/888-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - +13 more groups
- **[NanoCore RAT](../tools/nanocore-rat.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [TA2722](../actors/ta2722.md)
  - [Vendetta, TA2719](../actors/vendetta-ta2719.md)
- **[RevengeRAT](../tools/revengerat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
- **[888 RAT](../tools/888-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Hospitality

## References
- https://securelist.com/revengehotels/95229/

## Graph Relationships
- USES -> tool: `888-rat`
- USES -> tool: `nanocore-rat`
- USES -> tool: `njrat`
- USES -> tool: `revengerat`
- TARGETS -> sector: `hospitality`
- OPERATES_IN -> country: `unknown`

