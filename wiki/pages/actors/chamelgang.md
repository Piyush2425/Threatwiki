# ChamelGang

## Aliases
- CamoFei

## Description
(Positive Technologies) In Q2 2021, the PT Expert Security Center incident response team conducted an investigation in an energy company. The investigation revealed that the company's network had been compromised by an unknown group for the purpose of data theft. We gave the group the name ChamelGang (from the word 'chameleon'), because the group disguised its malware and network infrastructure under legitimate services of Microsoft, TrendMicro, McAfee, IBM, and Google. The attackers employed two methods. They acquired domains that imitate legitimate ones. In addition, the APT group placed SSL certificates that also imitated legitimate ones on its servers. To achieve their goal, the attackers used a trending penetration method—supply chain. The group compromised a subsidiary and penetrated the target company's network through it.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [FRP](../tools/frp.md) (used by 9 threat actors)
- [7-Zip](../tools/7-zip.md) (used by 7 threat actors)
- [Tiny SHell](../tools/tiny-shell.md) (used by 5 threat actors)
- [BeaconLoader](../tools/beaconloader.md) (used by 1 threat actors)
- [DoorMe](../tools/doorme.md) (used by 1 threat actors)
- [ProxyT](../tools/proxyt.md) (used by 1 threat actors)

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
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [TAG-38](../actors/tag-38.md)
  - [ToddyCat](../actors/toddycat.md)
  - [Volt Typhoon](../actors/volt-typhoon.md)
- **[7-Zip](../tools/7-zip.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [Karakurt](../actors/karakurt.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
  - [Traveling Spider](../actors/traveling-spider.md)
  - [UNC2447](../actors/unc2447.md)
- **[Tiny SHell](../tools/tiny-shell.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [FIN13](../actors/fin13.md)
  - [LightBasin](../actors/lightbasin.md)
  - [UNC2891](../actors/unc2891.md)
  - [UNC3886](../actors/unc3886.md)
- **[BeaconLoader](../tools/beaconloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DoorMe](../tools/doorme.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ProxyT](../tools/proxyt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022', 'activity': 'ChamelGang & Friends | Cyberespionage Groups Attacking Critical Infrastructure with Ransomware\nhttps://www.sentinelone.com/labs/chamelgang-attacking-critical-infrastructure-with-ransomware/'}
- {'date': '2023-06', 'activity': 'ChamelGang and ChamelDoH: A DNS-over-HTTPS implant\nhttps://stairwell.com/news/chamelgang-and-chameldoh-a-dns-over-https-implant/'}

## Countries
- China

## Sectors
- Aviation
- Energy
- Government

## References
- https://www.ptsecurity.com/ww-en/analytics/pt-esc-threat-intelligence/new-apt-group-chamelgang/

## Graph Relationships
- USES -> tool: `7-zip`
- USES -> tool: `beaconloader`
- USES -> tool: `cobalt-strike`
- USES -> tool: `doorme`
- USES -> tool: `frp`
- USES -> tool: `proxyt`
- USES -> tool: `tiny-shell`
- RELATED_TO -> operation: `date-2022-activity-chamelgang-friends-cyberespionage-groups-attacking-critical-infr-a7d2304d4c96`
- RELATED_TO -> operation: `date-2023-06-activity-chamelgang-and-chameldoh-a-dns-over-https-implant-nhttps-stai-13e140e10890`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

