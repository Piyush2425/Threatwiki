# Earth Alux

## Aliases
- None

## Description
(Trend Micro) The Earth Alux APT group’s schemes and tactics have been uncloaked through our relentless monitoring and investigation efforts. The China-linked intrusion set is actively launching cyberespionage attacks against the government, technology, logistics, manufacturing, telecommunications, IT services, and retail sectors.

The first sighting of its activity was in the second quarter of 2023; back then, it was predominantly observed in the APAC region. Around the middle of 2024, it was also spotted in Latin America.

Earth Alux has also been observed to conduct regular tests for some of its toolsets to ensure stealth and longevity in the target environment.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Godzilla](../tools/godzilla.md) (used by 4 threat actors)
- [MASQLOADER](../tools/masqloader.md) (used by 1 threat actors)
- [RAILLOAD](../tools/railload.md) (used by 1 threat actors)
- [RAILSETTER](../tools/railsetter.md) (used by 1 threat actors)
- [RSBINJECT](../tools/rsbinject.md) (used by 1 threat actors)
- [VARGEIT](../tools/vargeit.md) (used by 1 threat actors)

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
- **[Godzilla](../tools/godzilla.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
  - [TA554](../actors/ta554.md)
- **[MASQLOADER](../tools/masqloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RAILLOAD](../tools/railload.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RAILSETTER](../tools/railsetter.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RSBINJECT](../tools/rsbinject.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VARGEIT](../tools/vargeit.md)**: used by **1** threat actors.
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
- IT
- Manufacturing
- Retail
- Shipping and Logistics
- Technology
- Telecommunications

## References
- https://www.trendmicro.com/en_us/research/25/c/the-espionage-toolkit-of-earth-alux.html

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `godzilla`
- USES -> tool: `masqloader`
- USES -> tool: `railload`
- USES -> tool: `railsetter`
- USES -> tool: `rsbinject`
- USES -> tool: `vargeit`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

