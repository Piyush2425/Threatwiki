# Operation Armor Piercer

## Aliases
- None

## Description
(Talos) Cisco Talos recently discovered a malicious campaign targeting government employees and military personnel in the Indian sub-continent with two commercial and commodity RAT families known as NetwireRAT (aka NetwireRC) and WarzoneRAT (aka Ave Maria). The attackers delivered a variety of lures to their targets, predominantly posing as guides related to Indian governmental infrastructure and operations such as Kavach and I.T.-related guides in the form of malicious Microsoft Office documents (maldocs) and archives (RARs, ZIPs) containing loaders for the RATs.

Some of these lures and tactics utilized by the attackers bear a strong resemblance to the {{Transparent Tribe, APT 36}} and {{SideCopy}} APT groups, including the use of compromised websites and fake domains.

## Motivation
- Information theft and espionage

## Known Tools
- [NetWire RC](../tools/netwire-rc.md) (used by 7 threat actors)
- [Warzone RAT](../tools/warzone-rat.md) (used by 6 threat actors)

## Threat Actor Interconnection Index
- **[NetWire RC](../tools/netwire-rc.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [PassCV](../actors/passcv.md)
  - [RATicate](../actors/raticate.md)
  - [TA2541](../actors/ta2541.md)
- **[Warzone RAT](../tools/warzone-rat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Tomiris](../actors/tomiris.md)
  - [YoroTrooper](../actors/yorotrooper.md)

## Related Groups
- None

## Operations
- None

## Countries
- Pakistan

## Sectors
- Defense
- Government

## References
- https://blog.talosintelligence.com/2021/09/operation-armor-piercer.html

## Graph Relationships
- USES -> tool: `netwire-rc`
- USES -> tool: `warzone-rat`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `pakistan`

