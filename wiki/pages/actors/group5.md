# Group5

## Aliases
- G0043

## Description
(SecurityWeek) A threat actor using Iranian-language tools, Iranian hosting companies, operating from the Iranian IP space at times was observed targeting the Syrian opposition in an elaborately staged malware operation, Citizen Lab researchers reveal.

The operation was first noticed in late 2015, when a member of the Syrian opposition flagged a suspicious email containing a PowerPoint slideshow, which led researchers to a watering hole website with malicious programs, malicious PowerPoint files, and Android malware.

The threat actor was targeting Windows and Android devices of well-connected individuals in the Syrian opposition, researchers discovered. They called the actor Group5, because it targets Syrian opposition after regime-linked malware groups, the {{Syrian Electronic Army (SEA), Deadeye Jackal}}, ISIS (also known as the Islamic State or ISIL), and a group linked to Lebanon did the same in the past.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [NanoCore RAT](../tools/nanocore-rat.md) (used by 8 threat actors)
- [DroidJack](../tools/droidjack.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - +13 more groups
- **[NanoCore RAT](../tools/nanocore-rat.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2722](../actors/ta2722.md)
  - [Vendetta, TA2719](../actors/vendetta-ta2719.md)
- **[DroidJack](../tools/droidjack.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Pat Bear, APT-C-37](../actors/pat-bear-apt-c-37.md)

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- None

## References
- https://www.securityweek.com/iranian-actor-group5-targeting-syrian-opposition

## Graph Relationships
- USES -> tool: `droidjack`
- USES -> tool: `nanocore-rat`
- USES -> tool: `njrat`
- OPERATES_IN -> country: `iran`

