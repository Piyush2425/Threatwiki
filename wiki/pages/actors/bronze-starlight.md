# Bronze Starlight

## Aliases
- DEV-0401
- Cinnamon Tempest
- Operation ChattyGoblin
- SLIME34
- HighGround

## Description
(SecureWorks) BRONZE STARLIGHT has been active since mid 2021 and targets organizations globally across a range of industry verticals. The group leverages HUI Loader to load Cobalt Strike and PlugX payloads for command and control. CTU researchers have observed BRONZE STARLIGHT deploying ransomware to compromised networks as part of name-and-shame ransomware schemes, and posted victim names to leak sites.

CTU researchers assess with moderate confidence that BRONZE STARLIGHT is located in China based on observed tradecraft, including the use of HUI Loader and PlugX which are associated with China-based threat group activity. It is plausible that BRONZE STARLIGHT deploys ransomware as a smokescreen rather than for financial gain, with the underlying motivation of stealing intellectual property theft or conducting espionage.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [HUI Loader](../tools/hui-loader.md) (used by 2 threat actors)
- [AtomSilo](../tools/atomsilo.md) (used by 1 threat actors)
- [LockFile](../tools/lockfile.md) (used by 1 threat actors)
- [NightSky](../tools/nightsky.md) (used by 1 threat actors)
- [Pandora](../tools/pandora.md) (used by 1 threat actors)
- [Rook](../tools/rook.md) (used by 1 threat actors)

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
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
- **[HUI Loader](../tools/hui-loader.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
- **[AtomSilo](../tools/atomsilo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LockFile](../tools/lockfile.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NightSky](../tools/nightsky.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pandora](../tools/pandora.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Rook](../tools/rook.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023-03', 'activity': 'Chinese Entanglement | DLL Hijacking in the Asian Gambling Sector\nhttps://www.sentinelone.com/labs/chinese-entanglement-dll-hijacking-in-the-asian-gambling-sector/'}

## Countries
- China

## Sectors
- Casinos and Gambling

## References
- https://www.secureworks.com/research/threat-profiles/bronze-starlight
- https://www.secureworks.com/research/bronze-starlight-ransomware-operations-use-hui-loader

## Graph Relationships
- USES -> tool: `atomsilo`
- USES -> tool: `cobalt-strike`
- USES -> tool: `hui-loader`
- USES -> tool: `lockfile`
- USES -> tool: `nightsky`
- USES -> tool: `pandora`
- USES -> tool: `plugx`
- USES -> tool: `rook`
- RELATED_TO -> operation: `date-2023-03-activity-chinese-entanglement-dll-hijacking-in-the-asian-gambling-sect-d89f85ef6744`
- TARGETS -> sector: `casinos-and-gambling`
- OPERATES_IN -> country: `china`

