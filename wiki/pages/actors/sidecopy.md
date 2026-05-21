# SideCopy

## Aliases
- UNC2269
- White Dev 55
- Mocking Draco
- TAG-140
- G1008

## Description
(Seqrite) Operation SideCopy is active from early 2019, till date.
This cyber-operation has been only targeting Indian defence forces and armed forces personnel.
Malware modules seen are constantly under development and updated modules are released after a reconnaissance of victim data.
Actors are keeping track of malware detections and updating modules when detected by AV.
Almost all CnC belongs to Contabo GmbH and server names are similar to machine names found in the Transparent Tribe report.
This threat actor is misleading the security community by copying TTPs that point at {{SideWinder, Rattlesnake}} APT group.
We suspect this threat actor has links with {{Transparent Tribe, APT 36}} APT group.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [AresRAT](../tools/aresrat.md) (used by 2 threat actors)
- [Lilith RAT](../tools/lilith-rat.md) (used by 2 threat actors)
- [ActionRAT](../tools/actionrat.md) (used by 1 threat actors)
- [Allakore RAT](../tools/allakore-rat.md) (used by 1 threat actors)
- [CetaRAT](../tools/cetarat.md) (used by 1 threat actors)
- [DetaRAT](../tools/detarat.md) (used by 1 threat actors)
- [EpicenterRAT](../tools/epicenterrat.md) (used by 1 threat actors)
- [MargulasRAT](../tools/margulasrat.md) (used by 1 threat actors)
- [ReverseRAT](../tools/reverserat.md) (used by 1 threat actors)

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
- **[AresRAT](../tools/aresrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Fishing Elephant](../actors/fishing-elephant.md)
- **[Lilith RAT](../tools/lilith-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
- **[ActionRAT](../tools/actionrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Allakore RAT](../tools/allakore-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CetaRAT](../tools/cetarat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DetaRAT](../tools/detarat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EpicenterRAT](../tools/epicenterrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MargulasRAT](../tools/margulasrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ReverseRAT](../tools/reverserat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-07', 'activity': 'InSideCopy: How this APT continues to evolve its arsenal\nhttps://s3.amazonaws.com/talos-intelligence-site/production/document_files/files/000/095/591/original/062521_SideCopy_%281%29.pdf?1625657388'}
- {'date': '2023-02', 'activity': 'APT SideCopy Targeting Indian Government Entities\nhttps://threatmon.io/apt-sidecopy-targeting-indian-government-entities/'}
- {'date': '2023-03', 'activity': 'Notorious SideCopy APT group sets sights on India’s DRDO\nhttps://blog.cyble.com/2023/03/21/notorious-sidecopy-apt-group-sets-sights-on-indias-drdo/'}
- {'date': '2023-10', 'activity': 'SideCopy’s Multi-platform Onslaught: Leveraging WinRAR Zero-Day and Linux Variant of Ares RAT\nhttps://www.seqrite.com/blog/sidecopys-multi-platform-onslaught-leveraging-winrar-zero-day-and-linux-variant-of-ares-rat/'}
- {'date': '2024-12', 'activity': 'Goodbye HTA, Hello MSI: New TTPs and Clusters of an APT driven by Multi-Platform Attacks\nhttps://www.seqrite.com/blog/goodbye-hta-hello-msi-new-ttps-and-clusters-of-an-apt-driven-by-multi-platform-attacks/'}
- {'date': '2025-03', 'activity': 'DRAT V2: Updated DRAT Emerges in TAG-140’s Arsenal\nhttps://go.recordedfuture.com/hubfs/reports/cta-2025-0623.pdf'}

## Countries
- Pakistan

## Sectors
- None

## References
- https://www.seqrite.com/blog/operation-sidecopy/
- https://blog.malwarebytes.com/threat-intelligence/2021/12/sidecopy-apt-connecting-lures-to-victims-payloads-to-infrastructure/

## Graph Relationships
- USES -> tool: `actionrat`
- USES -> tool: `allakore-rat`
- USES -> tool: `aresrat`
- USES -> tool: `cetarat`
- USES -> tool: `detarat`
- USES -> tool: `epicenterrat`
- USES -> tool: `lilith-rat`
- USES -> tool: `margulasrat`
- USES -> tool: `njrat`
- USES -> tool: `reverserat`
- RELATED_TO -> operation: `date-2021-07-activity-insidecopy-how-this-apt-continues-to-evolve-its-arsenal-nhttp-7da7fd17d254`
- RELATED_TO -> operation: `date-2023-02-activity-apt-sidecopy-targeting-indian-government-entities-nhttps-thre-648596d6e6ed`
- RELATED_TO -> operation: `date-2023-03-activity-notorious-sidecopy-apt-group-sets-sights-on-india-s-drdo-nhtt-518342f630fa`
- RELATED_TO -> operation: `date-2023-10-activity-sidecopy-s-multi-platform-onslaught-leveraging-winrar-zero-da-2e4c69b63d7b`
- RELATED_TO -> operation: `date-2024-12-activity-goodbye-hta-hello-msi-new-ttps-and-clusters-of-an-apt-driven-369c7c1dcf95`
- RELATED_TO -> operation: `date-2025-03-activity-drat-v2-updated-drat-emerges-in-tag-140-s-arsenal-nhttps-go-r-817a5c04fe48`
- OPERATES_IN -> country: `pakistan`

