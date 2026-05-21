# Icefog, Dagger Panda

## Aliases
- Icefog
- Dagger Panda
- ATK 23
- Red Wendigo

## Description
(Kaspersky) “Icefog” is an Advanced Persistent Threat that has been active since at least 2011, targeting mostly Japan and South Korea. Known targets include governmental institutions, military contractors, maritime and shipbuilding groups, telecom operators, industrial and high-tech companies and mass media. The name “Icefog” comes from a string used in the command-and-control server name in one of the samples. The command-and-control software is named “Dagger Three”, in the Chinese language.

During Icefog attacks, several other malicious tools and backdoors were uploaded to the victims’ machines, for data exfiltration and lateral movement.

The later group {{RedAlpha}} has infrastructure overlap with Icefog.

## Motivation
- Information theft and espionage

## Known Tools
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [8.t Dropper](../tools/8-t-dropper.md) (used by 11 threat actors)
- [Icefog](../tools/icefog.md) (used by 2 threat actors)
- [Dagger Three](../tools/dagger-three.md) (used by 1 threat actors)
- [Javafog](../tools/javafog.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +5 more groups
- **[8.t Dropper](../tools/8-t-dropper.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Rancor](../actors/rancor.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [SharpPanda, Sharp Dragon](../actors/sharppanda-sharp-dragon.md)
  - [TA428](../actors/ta428.md)
  - [Tonto Team, HartBeat, Karma Panda](../actors/tonto-team-hartbeat-karma-panda.md)
  - +2 more groups
- **[Icefog](../tools/icefog.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [RedFoxtrot](../actors/redfoxtrot.md)
- **[Dagger Three](../tools/dagger-three.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Javafog](../tools/javafog.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014-01', 'activity': 'The Icefog APT Hits US Targets With Java Backdoor\nSince the publication of our report, the Icefog attackers went completely dark, shutting down all known command-and-control servers. Nevertheless, we continued to monitor the operation by sinkholing domains and  nalyzing victim connections. During this monitoring, we observed an interesting type of connection which seemed to indicate a Java version of Icefog, further to be referenced as “Javafog”.\nhttps://securelist.com/the-icefog-apt-hits-us-targets-with-java-backdoor/58209/'}
- {'date': '2015', 'activity': '“TOPNEWS” Campaign\nTarget: Government, media, and finance organizations in Russia and Mongolia.'}
- {'date': '2016', 'activity': '“APPER” Campaign\nTarget: Kazach officials.'}
- {'date': '2018', 'activity': '“WATERFIGHT” Campaign\nTarget: Water source provider, banks, and government entities in Turkey, India, Kazakhstan, Uzbekistan, and Tajikistan.'}
- {'date': '2018', 'activity': '“PHKIGHT” Campaign\nTarget: An unknown entity in the Philippines.'}
- {'date': '2018/2019', 'activity': '“SKYLINE” Campaign\nTarget: Organizations in Turkey and Kazakhstan.\nhttps://www.zdnet.com/article/ancient-icefog-apt-malware-spotted-again-in-new-wave-of-attacks/'}

## Countries
- China

## Sectors
- Aerospace
- Defense
- Government
- High-Tech
- Maritime and Shipbuilding
- Media
- Telecommunications
- Utilities
- others

## References
- https://media.kaspersky.com/en/icefog-apt-threat.pdf
- https://d2538mqrb7brka.cloudfront.net/wp-content/uploads/sites/43/2018/03/20133739/icefog.pdf
- https://speakerdeck.com/ashley920/into-the-fog-the-return-of-icefog-apt

## Graph Relationships
- USES -> tool: `8-t-dropper`
- USES -> tool: `dagger-three`
- USES -> tool: `icefog`
- USES -> tool: `javafog`
- USES -> tool: `shadowpad-winnti`
- RELATED_TO -> operation: `date-2014-01-activity-the-icefog-apt-hits-us-targets-with-java-backdoor-nsince-the-792f32e9ffc3`
- RELATED_TO -> operation: `date-2015-activity-topnews-campaign-ntarget-government-media-and-finance-organizati-ad2db3c7332a`
- RELATED_TO -> operation: `date-2016-activity-apper-campaign-ntarget-kazach-officials`
- RELATED_TO -> operation: `date-2018-activity-waterfight-campaign-ntarget-water-source-provider-banks-and-gove-c3bef452159b`
- RELATED_TO -> operation: `date-2018-activity-phkight-campaign-ntarget-an-unknown-entity-in-the-philippines`
- RELATED_TO -> operation: `date-2018-2019-activity-skyline-campaign-ntarget-organizations-in-turkey-and-kazakh-47f9521db488`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `maritime-and-shipbuilding`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `utilities`
- TARGETS -> sector: `others`
- OPERATES_IN -> country: `china`

