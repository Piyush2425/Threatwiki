# Aquatic Panda

## Aliases
- G0143

## Description
(CrowdStrike) AQUATIC PANDA is a China-based targeted intrusion adversary with a dual mission of intelligence collection and industrial espionage. It has likely operated since at least May 2020. AQUATIC PANDA operations have primarily focused on entities in the telecommunications, technology and government sectors. AQUATIC PANDA relies heavily on Cobalt Strike, and its toolset includes the unique Cobalt Strike downloader tracked as FishMaster. AQUATIC PANDA has also been observed delivering njRAT payloads to targets.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [Fishmaster](../tools/fishmaster.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - [Bronze Starlight](../actors/bronze-starlight.md)
  - +58 more groups
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - +13 more groups
- **[Fishmaster](../tools/fishmaster.md)**: used by **1** threat actors.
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
- Technology
- Telecommunications

## References
- https://www.crowdstrike.com/blog/overwatch-exposes-aquatic-panda-in-possession-of-log-4-shell-exploit-tools/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `fishmaster`
- USES -> tool: `njrat`
- TARGETS -> sector: `government`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

