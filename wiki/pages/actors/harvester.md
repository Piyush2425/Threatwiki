# Harvester

## Aliases
- None

## Description
(Symantec) A previously unseen actor, likely nation-state-backed, is targeting organizations in South Asia, with a focus on Afghanistan, in what appears to be an information-stealing campaign using a new toolset.

The Harvester group uses both custom malware and publicly available tools in its attacks, which began in June 2021, with the most recent activity seen in October 2021. Sectors targeted include telecommunications, government, and information technology (IT). The capabilities of the tools, their custom development, and the victims targeted, all suggest that Harvester is a nation-state-backed actor.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Metasploit](../tools/metasploit.md) (used by 9 threat actors)
- [Graphon](../tools/graphon.md) (used by 1 threat actors)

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
- **[Metasploit](../tools/metasploit.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MoneyTaker](../actors/moneytaker.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[Graphon](../tools/graphon.md)**: used by **1** threat actors.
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
- IT
- Telecommunications

## References
- https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/harvester-new-apt-attacks-asia

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `graphon`
- USES -> tool: `metasploit`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

