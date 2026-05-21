# Whitefly, Mofang

## Aliases
- Whitefly
- Mofang
- TEMP.Mimic
- Bronze Walker
- ATK 83
- SectorM04
- Superman
- G0103
- G0107

## Description
(Fox-IT) Mofang is a threat actor that almost certainly operates out of China and is probably government-affiliated. It is highly likely that Mofang’s targets are selected based on involvement with investments, or technological advances that could be perceived as a threat to the Chinese sphere of influence. This is most clearly the case in a campaign focusing on government and critical infrastructure of Myanmar that is described in this report. Chances are about even, though, that Mofang is a relevant threat actor to any organization that invests in Myanmar or is otherwise politically involved. In addition to the campaign in Myanmar, Mofang has been observed to attack targets across multiple sectors (government, military, critical infrastructure and the automotive and weapon industries) in multiple countries.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Nibatad](../tools/nibatad.md) (used by 1 threat actors)
- [ShimRAT](../tools/shimrat.md) (used by 1 threat actors)
- [Termite](../tools/termite.md) (used by 1 threat actors)
- [Vcrodat](../tools/vcrodat.md) (used by 1 threat actors)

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
- **[Nibatad](../tools/nibatad.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ShimRAT](../tools/shimrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Termite](../tools/termite.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Vcrodat](../tools/vcrodat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-07', 'activity': 'Breach of SingHealth\nhttps://www.reuters.com/article/us-singapore-cyberattack/cyberattack-on-singapore-health-database-steals-details-of-1-5-million-including-pm-idUSKBN1KA14J\nhttps://redalert.nshc.net/2019/03/19/sectorm04-targeting-singapore-custom-malware-analysis/'}

## Countries
- [Unknown]

## Sectors
- Automotive
- Critical infrastructure
- Defense
- Engineering
- Government
- Healthcare
- Media
- Telecommunications
- weapon industries

## References
- https://foxitsecurity.files.wordpress.com/2016/06/fox-it_mofang_threatreport_tlp-white.pdf
- https://www.symantec.com/blogs/threat-intelligence/whitefly-espionage-singapore

## Graph Relationships
- USES -> tool: `mimikatz`
- USES -> tool: `nibatad`
- USES -> tool: `shimrat`
- USES -> tool: `termite`
- USES -> tool: `vcrodat`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2018-07-activity-breach-of-singhealth-nhttps-www-reuters-com-article-us-singap-ef1853c7b26f`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `critical-infrastructure`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `weapon-industries`
- OPERATES_IN -> country: `unknown`

