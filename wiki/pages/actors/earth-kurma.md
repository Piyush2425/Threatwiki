# Earth Kurma

## Aliases
- None

## Description
(Trend Micro) Trend Research uncovered a sophisticated APT campaign targeting government and telecommunications sectors in Southeast Asia. Named Earth Kurma, the attackers use advanced custom malware, rootkits, and cloud storage services for data exfiltration. Earth Kurma demonstrates adaptive malware toolsets, strategic infrastructure abuse, and complex evasion techniques.

This campaign poses a high business risk due to targeted espionage, credential theft, persistent foothold established through kernel-level rootkits, and data exfiltration via trusted cloud platforms.

Organizations primarily in government and telecommunications sectors in Southeast Asia (particularly the Philippines, Vietnam, Thailand, Malaysia) are affected. Organizations face potential compromise of sensitive government and telecommunications data, with attackers maintaining prolonged, undetected access to their networks.

May be related to {{Operation TunnelSnake}} or {{ToddyCat}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Moriya](../tools/moriya.md) (used by 2 threat actors)
- [SIMPOBOXSPY](../tools/simpoboxspy.md) (used by 2 threat actors)
- [DMLOADER](../tools/dmloader.md) (used by 1 threat actors)
- [DUNLOADER](../tools/dunloader.md) (used by 1 threat actors)
- [KRNRAT](../tools/krnrat.md) (used by 1 threat actors)
- [ODRIZ](../tools/odriz.md) (used by 1 threat actors)
- [TESDAT](../tools/tesdat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[Moriya](../tools/moriya.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation TunnelSnake](../actors/operation-tunnelsnake.md)
- **[SIMPOBOXSPY](../tools/simpoboxspy.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [ToddyCat](../actors/toddycat.md)
- **[DMLOADER](../tools/dmloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DUNLOADER](../tools/dunloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KRNRAT](../tools/krnrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ODRIZ](../tools/odriz.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TESDAT](../tools/tesdat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government
- Telecommunications

## References
- https://www.trendmicro.com/en_us/research/25/d/earth-kurma-apt-campaign.html

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `dmloader`
- USES -> tool: `dunloader`
- USES -> tool: `krnrat`
- USES -> tool: `moriya`
- USES -> tool: `odriz`
- USES -> tool: `simpoboxspy`
- USES -> tool: `tesdat`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

