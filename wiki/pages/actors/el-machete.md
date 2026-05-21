# El Machete

## Aliases
- TEMP.Andromeda
- APT-C-43
- ATK 97
- TAG-NS1
- G0095

## Description
(Kaspersky) “Machete” is a targeted attack campaign with Spanish speaking roots. We believe this campaign started in 2010 and was renewed with an improved infrastructure in 2012. The operation may be still “active”.

The malware is distributed via social engineering techniques, which includes spear-phishing emails and infections via Web by a fake Blog website. We have found no evidence of exploits targeting zero-day vulnerabilities. Both the attackers and the victims appear to be Spanish-speaking.

In some cases, such as Russia, the target appears to be an embassy from one of the countries of this list.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [LokiBot](../tools/lokibot.md) (used by 5 threat actors)
- [Machete](../tools/machete.md) (used by 1 threat actors)
- [Pyark](../tools/pyark.md) (used by 1 threat actors)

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
- **[LokiBot](../tools/lokibot.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [RATicate](../actors/raticate.md)
  - [Sweed](../actors/sweed.md)
- **[Machete](../tools/machete.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pyark](../tools/pyark.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-03', 'activity': 'We’ve found that this group has continued to operate successfully, predominantly in Latin America, since 2014. All attackers simply moved to new C2 infrastructure, based largely around dynamic DNS domains, in addition to making minimal changes to the malware in order to evade signature-based detection.\nhttps://threatvector.cylance.com/en_us/home/el-machete-malware-attacks-cut-through-latam.html'}
- {'date': '2019-03', 'activity': 'From the end of March up until the end of May 2019, ESET researchers observed that there were more than 50 victimized computers actively communicating with the C&C server. This amounts to gigabytes of data being uploaded every week.\nhttps://www.welivesecurity.com/2019/08/05/sharpening-machete-cyberespionage/'}
- {'date': '2020-06', 'activity': 'Operation “HpReact”\nIn June 2020, 360 Security Center discovered a new backdoor Pyark written in Python by the fileless attack protection function.\nhttps://blog.360totalsecurity.com/en/apt-c-43-steals-venezuelan-military-secrets-to-provide-intelligence-support-for-the-reactionaries-hpreact-campaign/'}
- {'date': '2022-03', 'activity': 'In mid-March, El Machete was spotted sending spear-phishing emails to financial organizations in Nicaragua, with an attached Word document titled “Dark plans of the neo-Nazi regime in Ukraine.”\nhttps://research.checkpoint.com/2022/state-sponsored-attack-groups-capitalise-on-russia-ukraine-war-for-cyber-espionage/'}

## Countries
- [Unknown]

## Sectors
- Defense
- Education
- Embassies
- Energy
- Government
- Telecommunications

## References
- https://securelist.com/el-machete/66108/

## Graph Relationships
- USES -> tool: `lokibot`
- USES -> tool: `machete`
- USES -> tool: `pyark`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2017-03-activity-we-ve-found-that-this-group-has-continued-to-operate-successf-095c5fd3a5dc`
- RELATED_TO -> operation: `date-2019-03-activity-from-the-end-of-march-up-until-the-end-of-may-2019-eset-resea-ac88bb3262c9`
- RELATED_TO -> operation: `date-2020-06-activity-operation-hpreact-nin-june-2020-360-security-center-discovere-a32604b3d829`
- RELATED_TO -> operation: `date-2022-03-activity-in-mid-march-el-machete-was-spotted-sending-spear-phishing-em-7a85f654905c`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

