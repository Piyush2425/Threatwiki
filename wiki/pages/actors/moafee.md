# Moafee

## Aliases
- G0002

## Description
Moafee is a threat group that appears to operate from the Guandong Province of China. Due to overlapping TTPs, including similar custom tools, Moafee is thought to have a direct or indirect relationship with the threat group {{DragonOK}}.

(FireEye) The attack group “Moafee” (named after their command and control infrastructure) appears to operate out of the Guangdong province in China and is known to target the governments and military organizations of countries with national interests in the South China Sea. The seas in this region have multiple claims of sovereignty and hold high significance, as it is the second busiest sea-lane in the world and are known to be rich in resources such as rare earth metals, crude oil, and natural gas. We have also observed the Moafee group target organizations within the US defense industrial base.

## Motivation
- Information theft and espionage

## Known Tools
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [HTran](../tools/htran.md) (used by 10 threat actors)
- [Mongall](../tools/mongall.md) (used by 3 threat actors)
- [NFlog](../tools/nflog.md) (used by 2 threat actors)
- [NewCT2](../tools/newct2.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups
- **[HTran](../tools/htran.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonOK](../actors/dragonok.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gallium](../actors/gallium.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - [Scarlet Mimic](../actors/scarlet-mimic.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[Mongall](../tools/mongall.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Aoqin Dragon](../actors/aoqin-dragon.md)
  - [DragonOK](../actors/dragonok.md)
- **[NFlog](../tools/nflog.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DragonOK](../actors/dragonok.md)
- **[NewCT2](../tools/newct2.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Government

## References
- https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-operation-quantum-entanglement.pdf

## Graph Relationships
- USES -> tool: `htran`
- USES -> tool: `mongall`
- USES -> tool: `newct2`
- USES -> tool: `nflog`
- USES -> tool: `poison-ivy`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

