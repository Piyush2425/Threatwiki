# Operation Spalax

## Aliases
- None

## Description
(ESET) In 2020 ESET saw several attacks targeting Colombian entities exclusively. These attacks are still ongoing at the time of writing and are focused on both government institutions and private companies. For the latter, the most targeted sectors are energy and metallurgical. The attackers rely on the use of remote access trojans, most likely to spy on their victims. They have a large network infrastructure for command and control: ESET observed at least 24 different IP addresses in use in the second half of 2020. These are probably compromised devices that act as proxies for their C&C servers. This, combined with the use of dynamic DNS services, means that their infrastructure never stays still. We have seen at least 70 domain names active in this timeframe and they register new ones on a regular basis.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [RemcosRAT](../tools/remcosrat.md) (used by 12 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - +13 more groups
- **[RemcosRAT](../tools/remcosrat.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Gamaredon Group](../actors/gamaredon-group.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [RATicate](../actors/raticate.md)
  - +3 more groups
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Energy
- Government

## References
- https://www.welivesecurity.com/2021/01/12/operation-spalax-targeted-malware-attacks-colombia/

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `njrat`
- USES -> tool: `remcosrat`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

