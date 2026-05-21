# Tonto Team, HartBeat, Karma Panda

## Aliases
- Tonto Team
- HeartBeat
- Karma Panda
- CactusPete
- Bronze Huntley
- Earth Akhlut
- LoneRanger
- TAG-74
- G0131

## Description
(Trend Micro) The first HeartBeat campaign remote access tool (RAT) component was discovered in June 2012 in a Korean newspaper company network. Further investigation revealed that the campaign has been actively distributing their RAT component to their targets in 2011 and the first half of 2012. Furthermore, we uncovered one malware component that dates back to November 2009. This indicates that the campaign started during that time or earlier.

The HeartBeat campaign appears to target government organizations and institutions or communities that are in some way related to the South Korean government. Specifically, we were able to identify the following targets:

• Political parties
• Media outfits
• A national policy research institute
• A military branch of South Korean armed forces
• A small business sector organization
• Branches of South Korean government

The profile of their targets suggests that the motive behind the campaign may be politically motivated.

(Kaspersky) The actor has quite likely relied on much the same codebase and implant variants for the past six years. However these have broadened substantially since 2018. The group spear-phishes its targets, deploys Word and Equation Editor exploits and an appropriated/repackaged {{DarkHotel}} VBScript zero-day, delivers modified and compiled unique Mimikatz variants, GSEC and WCE credential stealers, a keylogger, various Escalation of Privilege exploits, various older utilities and an updated set of backdoors, and what appear to be new variants of custom downloader and backdoor modules.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [8.t Dropper](../tools/8-t-dropper.md) (used by 11 threat actors)
- [Bioazih](../tools/bioazih.md) (used by 1 threat actors)
- [Bisonal](../tools/bisonal.md) (used by 1 threat actors)
- [Dexbia](../tools/dexbia.md) (used by 1 threat actors)
- [DoubleT](../tools/doublet.md) (used by 1 threat actors)
- [Flapjack](../tools/flapjack.md) (used by 1 threat actors)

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
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - +5 more groups
- **[8.t Dropper](../tools/8-t-dropper.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Rancor](../actors/rancor.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [SharpPanda, Sharp Dragon](../actors/sharppanda-sharp-dragon.md)
  - [TA428](../actors/ta428.md)
  - +2 more groups
- **[Bioazih](../tools/bioazih.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Bisonal](../tools/bisonal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Dexbia](../tools/dexbia.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DoubleT](../tools/doublet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Flapjack](../tools/flapjack.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2009-11', 'activity': 'Operation “Bitter Biscuit”\nhttps://asec.ahnlab.com/1078'}
- {'date': '2017-02', 'activity': "FireEye's director of cyber-espionage analysis John Hultquist told the Wall Street Journal that FireEye had detected a surge in attacks against South Korean targets from China since February, when South Korea announced it would deploy THAAD in response to North Korean missile tests.\nhttps://arstechnica.com/information-technology/2017/04/researchers-claim-china-trying-to-hack-south-korea-missile-defense-efforts/"}
- {'date': '2019-03', 'activity': 'CactusPete APT group’s updated Bisonal backdoor\nThe backdoor was used to target financial and military organizations in Eastern Europe\nhttps://securelist.com/cactuspete-apt-groups-updated-bisonal-backdoor/97962/'}
- {'date': '2019 Late', 'activity': 'At the end of 2019 the group seemed to shift towards a heavier focus on Mongolian and Russian organizations.\nhttps://securelist.com/apt-trends-report-q1-2020/96826/'}
- {'date': '2019-12', 'activity': 'In this campaign, the CactusPete threat actor used a new method to drop an updated version of the DoubleT backdoor onto the computers.\nhttps://securelist.com/apt-trends-report-q2-2020/97937/'}
- {'date': '2020', 'activity': 'Multi-year Chinese APT Campaign Targets South Korean Academic, Government, and Political Entities\nhttps://go.recordedfuture.com/hubfs/reports/cta-2023-0919.pdf'}
- {'date': '2021-03', 'activity': 'Exchange servers under siege from at least 10 APT groups\nhttps://www.welivesecurity.com/2021/03/10/exchange-servers-under-siege-10-apt-groups/'}
- {'date': '2022-06', 'activity': 'Nice Try Tonto Team\nhttps://www.group-ib.com/blog/tonto-team/'}
- {'date': '2023-04', 'activity': 'Tonto Team Using Anti-Malware Related Files for DLL Side-Loading\nhttps://asec.ahnlab.com/en/51746/'}

## Countries
- China

## Sectors
- Defense
- Financial
- Government
- IT
- Media

## References
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp_the-heartbeat-apt-campaign.pdf
- https://securelist.com/apt-trends-report-q1-2019/90643/
- https://www.fireeye.com/content/dam/fireeye-www/summit/cds-2019/presentations/cds19-executive-s08-achievement-unlocked.pdf
- https://blog.talosintelligence.com/2020/03/bisonal-10-years-of-play.html

## Graph Relationships
- USES -> tool: `8-t-dropper`
- USES -> tool: `bioazih`
- USES -> tool: `bisonal`
- USES -> tool: `dexbia`
- USES -> tool: `doublet`
- USES -> tool: `flapjack`
- USES -> tool: `mimikatz`
- USES -> tool: `shadowpad-winnti`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2009-11-activity-operation-bitter-biscuit-nhttps-asec-ahnlab-com-1078`
- RELATED_TO -> operation: `date-2017-02-activity-fireeye-s-director-of-cyber-espionage-analysis-john-hultquist-11a4c2f2f4eb`
- RELATED_TO -> operation: `date-2019-03-activity-cactuspete-apt-group-s-updated-bisonal-backdoor-nthe-backdoor-b282db62af18`
- RELATED_TO -> operation: `date-2019-late-activity-at-the-end-of-2019-the-group-seemed-to-shift-towards-a-heav-b562a6dfd3c2`
- RELATED_TO -> operation: `date-2019-12-activity-in-this-campaign-the-cactuspete-threat-actor-used-a-new-metho-12ba51c0e48c`
- RELATED_TO -> operation: `date-2020-activity-multi-year-chinese-apt-campaign-targets-south-korean-academic-go-ea31a7ec0cee`
- RELATED_TO -> operation: `date-2021-03-activity-exchange-servers-under-siege-from-at-least-10-apt-groups-nhtt-54ce92dbb559`
- RELATED_TO -> operation: `date-2022-06-activity-nice-try-tonto-team-nhttps-www-group-ib-com-blog-tonto-team`
- RELATED_TO -> operation: `date-2023-04-activity-tonto-team-using-anti-malware-related-files-for-dll-side-load-3b62f1d2d1c3`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `china`

