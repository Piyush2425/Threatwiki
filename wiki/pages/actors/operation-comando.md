# Operation Comando

## Aliases
- None

## Description
(Palo Alto) In December 2018, Palo Alto Networks Unit 42 researchers identified an ongoing campaign with a strong focus on the hospitality sector, specifically on hotel reservations. Although our initial analysis didn’t show any novel or advanced techniques, we did observe strong persistence during the campaign that triggered our curiosity.

We followed network traces and pivoted on the information left behind by this actor, such as open directories, document metadata, and binary peculiarities, which enabled us to find a custom-made piece of malware, that we named “CapturaTela”. Our discovery of this malware family shows the reason for the persistent focus on hotel reservations as a primary vector: stealing credit card information from customers.

We profiled this threat actor and that has resulted in uncovering not only their delivery mechanisms, but also their arsenal of remote access tools and info-stealing trojans, both acquired from underground forums as well as open source tools found in GitHub repositories.

## Motivation
- Financial crime

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [RemcosRAT](../tools/remcosrat.md) (used by 12 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [NanoCore RAT](../tools/nanocore-rat.md) (used by 8 threat actors)
- [RevengeRAT](../tools/revengerat.md) (used by 6 threat actors)
- [LimeRAT](../tools/limerat.md) (used by 2 threat actors)
- [CapturaTela](../tools/capturatela.md) (used by 1 threat actors)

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
  - [Operation Spalax](../actors/operation-spalax.md)
  - [RATicate](../actors/raticate.md)
  - +3 more groups
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups
- **[NanoCore RAT](../tools/nanocore-rat.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2722](../actors/ta2722.md)
  - [Vendetta, TA2719](../actors/vendetta-ta2719.md)
- **[RevengeRAT](../tools/revengerat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
- **[LimeRAT](../tools/limerat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
- **[CapturaTela](../tools/capturatela.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Hospitality
- specifically on hotel reservations

## References
- https://unit42.paloaltonetworks.com/operation-comando-or-how-to-run-a-cheap-and-effective-credit-card-business/

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `capturatela`
- USES -> tool: `limerat`
- USES -> tool: `nanocore-rat`
- USES -> tool: `njrat`
- USES -> tool: `remcosrat`
- USES -> tool: `revengerat`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `specifically-on-hotel-reservations`
- OPERATES_IN -> country: `unknown`

