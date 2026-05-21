# SharpPanda, Sharp Dragon

## Aliases
- SharpPanda
- Sharp Dragon

## Description
(Check Point) Check Point Research identified an ongoing surveillance operation targeting a Southeast Asian government. The attackers use spear-phishing to gain initial access and leverage old Microsoft Office vulnerabilities together with the chain of in-memory loaders to attempt and install a previously unknown backdoor on victim’s machines.

Our investigation shows the operation was carried out by what we believe is a Chinese APT group that has been testing and refining the tools in its arsenal for at least 3 years.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [8.t Dropper](../tools/8-t-dropper.md) (used by 11 threat actors)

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
- **[8.t Dropper](../tools/8-t-dropper.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Rancor](../actors/rancor.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [TA428](../actors/ta428.md)
  - [Tonto Team, HartBeat, Karma Panda](../actors/tonto-team-hartbeat-karma-panda.md)
  - +2 more groups

## Related Groups
- None

## Operations
- {'date': '2024', 'activity': 'Chinese Espionage Campaign Expands to Target Africa and The Caribbean\nhttps://blog.checkpoint.com/research/chinese-espionage-campaign-expands-to-target-africa-and-the-caribbean/'}
- {'date': '2024-03', 'activity': "Inside the SharpPanda's Malware Targeting Malaysia\nhttps://notes.netbytesec.com/2024/05/inside-sharppandas-malware-targeting.html"}

## Countries
- China

## Sectors
- Government

## References
- https://research.checkpoint.com/2021/chinese-apt-group-targets-southeast-asian-government-with-previously-unknown-backdoor/

## Graph Relationships
- USES -> tool: `8-t-dropper`
- USES -> tool: `cobalt-strike`
- RELATED_TO -> operation: `date-2024-activity-chinese-espionage-campaign-expands-to-target-africa-and-the-cari-23c6e708eb38`
- RELATED_TO -> operation: `date-2024-03-activity-inside-the-sharppanda-s-malware-targeting-malaysia-nhttps-not-5f7b407e147c`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

