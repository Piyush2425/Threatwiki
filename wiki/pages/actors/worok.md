# Worok

## Aliases
- None

## Description
(ESET) ESET researchers recently found targeted attacks that used undocumented tools against various high-profile companies and local governments mostly in Asia. These attacks were conducted by a previously unknown espionage group that we have named Worok and that has been active since at least 2020. Worok’s toolset includes a C++ loader CLRLoad, a PowerShell backdoor PowHeartBeat, and a C# loader PNGLoad that uses steganography to extract hidden malicious payloads from PNG files.

Activity times and toolset indicate possible ties with {{TA428}}, but we make this assessment with low confidence.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [nbtscan](../tools/nbtscan.md) (used by 16 threat actors)
- [reGeorg](../tools/regeorg.md) (used by 8 threat actors)
- [EarthWorm](../tools/earthworm.md) (used by 6 threat actors)
- [CLRLoad](../tools/clrload.md) (used by 1 threat actors)
- [PNGLoad](../tools/pngload.md) (used by 1 threat actors)
- [PowHeartBeat](../tools/powheartbeat.md) (used by 1 threat actors)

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
- **[nbtscan](../tools/nbtscan.md)**: used by **16** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gallium](../actors/gallium.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - +7 more groups
- **[reGeorg](../tools/regeorg.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Dalbit](../actors/dalbit.md)
  - [Elephant Beetle](../actors/elephant-beetle.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Iridium](../actors/iridium.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[EarthWorm](../tools/earthworm.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Velvet Ant](../actors/velvet-ant.md)
- **[CLRLoad](../tools/clrload.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PNGLoad](../tools/pngload.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PowHeartBeat](../tools/powheartbeat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Energy
- Financial
- Government
- Telecommunications

## References
- https://www.welivesecurity.com/2022/09/06/worok-big-picture/

## Graph Relationships
- USES -> tool: `clrload`
- USES -> tool: `earthworm`
- USES -> tool: `mimikatz`
- USES -> tool: `nbtscan`
- USES -> tool: `pngload`
- USES -> tool: `powheartbeat`
- USES -> tool: `regeorg`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

