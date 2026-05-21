# WIRTE Group

## Aliases
- White Dev 21
- G0090

## Description
(LAB52) The DFIR (Digital Forensics and Incident Response) team of S2 Grupo first identified this actor in August 2018 and since then the follow-up has been carried out during the last few months.

This group attacks the Middle East and does not use very sophisticated mechanisms, at least in the campaign started in August 2018 which was monitored. It is considered unsophisticated by the fact that the scripts are unobtrusive, communications go unencrypted by HTTP, they use Powershell (increasingly monitored), and so on. Despite this apparently unsophisticated modus operandi compared to other actors, they manage to infect their victims and carry out their objectives. In addition, as will be seen during the report, the detection rate of some of the scripts in December 2018 by the main antivirus manufacturers is low, an aspect that must be highlighted. We must be aware that once these scripts are executed, it is when the behavior analysis of many solutions will detect them, but this fact has not been studied by LAB52.

This actor in all the artifacts analyzed shows his victims a decoy document in Arabic with different themes.

## Motivation
- Information theft and espionage
- Sabotage and destruction

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [EmpireProject](../tools/empireproject.md) (used by 10 threat actors)
- [H-Worm](../tools/h-worm.md) (used by 4 threat actors)
- [SameCoin](../tools/samecoin.md) (used by 1 threat actors)
- [several-vbscript-powershell-and-vba-scripts](../tools/several-vbscript-powershell-and-vba-scripts.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[EmpireProject](../tools/empireproject.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CopyKittens, Slayer Kitten](../actors/copykittens-slayer-kitten.md)
  - [FIN10](../actors/fin10.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [LockBit Gang](../actors/lockbit-gang.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +1 more groups
- **[H-Worm](../tools/h-worm.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - [Pat Bear, APT-C-37](../actors/pat-bear-apt-c-37.md)
  - [TA2541](../actors/ta2541.md)
- **[SameCoin](../tools/samecoin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[several-vbscript-powershell-and-vba-scripts](../tools/several-vbscript-powershell-and-vba-scripts.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-02', 'activity': 'Hamas-affiliated Threat Actor WIRTE Continues its Middle East Operations and Moves to Disruptive Activity\nhttps://research.checkpoint.com/2024/hamas-affiliated-threat-actor-expands-to-disruptive-activity/'}

## Countries
- [Middle East]

## Sectors
- Defense
- Government
- diplomats

## References
- https://lab52.io/blog/wirte-group-attacking-the-middle-east/
- https://blog.talosintelligence.com/2018/02/targeted-attacks-in-middle-east.html
- https://securelist.com/wirtes-campaign-in-the-middle-east-living-off-the-land-since-at-least-2019/105044/

## Graph Relationships
- USES -> tool: `empireproject`
- USES -> tool: `h-worm`
- USES -> tool: `samecoin`
- USES -> tool: `living-off-the-land`
- USES -> tool: `several-vbscript-powershell-and-vba-scripts`
- RELATED_TO -> operation: `date-2024-02-activity-hamas-affiliated-threat-actor-wirte-continues-its-middle-east-ebe0e787a8cd`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `diplomats`
- OPERATES_IN -> country: `middle-east`

