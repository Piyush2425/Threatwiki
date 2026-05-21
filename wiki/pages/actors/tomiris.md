# Tomiris

## Aliases
- None

## Description
(Kaspersky) Tomiris focuses on intelligence gathering in Central Asia. Tomiris’s endgame consistently appears to be the regular theft of internal documents.

The threat actor targets government and diplomatic entities in the CIS. The occasional victims discovered in other regions (such as the Middle East or South-East Asia) turn out to be foreign representations of CIS countries, illustrating Tomiris’s narrow focus.

It is characterized by its tendency to develop numerous low-sophistication “burner” implants in a variety of programming languages that are repeatedly deployed against the same targets, using elementary but efficient packaging and distribution techniques. Tomiris occasionally leverages commercial or open-source RATs.<nr />
Language artifacts discovered in Tomiris’s implant families and infrastructure from distinct campaigns all indicate that the threat actor is Russian-speaking.

Overall, Tomiris is a very agile and determined actor, open to experimentation – for instance with delivery methods (DNS hijacking) or command and control (C2) channels (Telegram).

Kaspersky also asserts that there exists a form of deliberate cooperation between Tomiris and {{Turla, Waterbug, Venomous Bear}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Meterpreter](../tools/meterpreter.md) (used by 10 threat actors)
- [Warzone RAT](../tools/warzone-rat.md) (used by 6 threat actors)
- [KopiLuwak](../tools/kopiluwak.md) (used by 2 threat actors)
- [RocketMan](../tools/rocketman.md) (used by 2 threat actors)
- [Topinambour](../tools/topinambour.md) (used by 2 threat actors)
- [Tunnus](../tools/tunnus.md) (used by 2 threat actors)
- [JLOGRAB](../tools/jlograb.md) (used by 1 threat actors)
- [JLORAT](../tools/jlorat.md) (used by 1 threat actors)
- [RATel](../tools/ratel.md) (used by 1 threat actors)
- [Roopy](../tools/roopy.md) (used by 1 threat actors)
- [Telemiris](../tools/telemiris.md) (used by 1 threat actors)
- [Tomiris](../tools/tomiris.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Meterpreter](../tools/meterpreter.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [FIN7](../actors/fin7.md)
  - [GCMAN](../actors/gcman.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[Warzone RAT](../tools/warzone-rat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Operation Armor Piercer](../actors/operation-armor-piercer.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [YoroTrooper](../actors/yorotrooper.md)
- **[KopiLuwak](../tools/kopiluwak.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[RocketMan](../tools/rocketman.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[Topinambour](../tools/topinambour.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[Tunnus](../tools/tunnus.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[JLOGRAB](../tools/jlograb.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[JLORAT](../tools/jlorat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RATel](../tools/ratel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Roopy](../tools/roopy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Telemiris](../tools/telemiris.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tomiris](../tools/tomiris.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://securelist.com/tomiris-called-they-want-their-turla-malware-back/109552/

## Graph Relationships
- USES -> tool: `jlograb`
- USES -> tool: `jlorat`
- USES -> tool: `kopiluwak`
- USES -> tool: `meterpreter`
- USES -> tool: `ratel`
- USES -> tool: `rocketman`
- USES -> tool: `roopy`
- USES -> tool: `telemiris`
- USES -> tool: `tomiris`
- USES -> tool: `topinambour`
- USES -> tool: `tunnus`
- USES -> tool: `warzone-rat`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

