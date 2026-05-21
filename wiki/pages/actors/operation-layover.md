# Operation Layover

## Aliases
- None

## Description
(Talos) Cisco Talos and other security researchers have recently reported on a series of malicious campaigns targeting the aviation industry. These reports mainly center around the crypter that hides the usage of commodity malicious remote access tools.

We decided this would be a good starting point to demonstrate how a researcher can pivot from the initial discovery of a RAT and eventually profile a threat actor. This post will show how we discovered previous campaigns targeting the aviation industry, which links back to an actor that's been active for approximately six years.

We believe the actor is based out of Nigeria with a high degree of confidence and doesn't seem to be technically sophisticated, using off-the-shelf malware since the beginning of its activities without developing its own malware. The actor also buys the crypters that allow the usage of such malware without being detected, throughout the years it has used several different cryptors, mostly bought on online forums.

We also believe with a high degree of confidence that the actor has been active for at least five years. For the last two, they've been targeting the aviation industry, while conducting other campaigns at the same time. Pivoting from an initial discovery is not an exact science — in this process, a researcher must assert a certain level of confidence in these associations.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [CyberGate RAT](../tools/cybergate-rat.md) (used by 2 threat actors)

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
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups
- **[CyberGate RAT](../tools/cybergate-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Packrat](../actors/packrat.md)

## Related Groups
- None

## Operations
- None

## Countries
- Nigeria

## Sectors
- None

## References
- https://blog.talosintelligence.com/2021/09/operation-layover-how-we-tracked-attack.html

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `cybergate-rat`
- USES -> tool: `njrat`
- OPERATES_IN -> country: `nigeria`

