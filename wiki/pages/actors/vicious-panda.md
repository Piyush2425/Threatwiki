# Vicious Panda

## Aliases
- Bronze Dudley

## Description
(Check Point) Check Point Research discovered a new campaign against the Mongolian public sector, which takes advantage of the current Coronavirus scare, in order to deliver a previously unknown malware implant to the target.

A closer look at this campaign allowed us to tie it to other operations which were carried out by the same anonymous group, dating back to at least 2016. Over the years, these operations targeted different sectors in multiple countries, such as Ukraine, Russia, and Belarus.

## Motivation
- Information theft and espionage

## Known Tools
- [8.t Dropper](../tools/8-t-dropper.md) (used by 11 threat actors)
- [BBSRAT](../tools/bbsrat.md) (used by 2 threat actors)
- [Byeby](../tools/byeby.md) (used by 2 threat actors)
- [Enfal](../tools/enfal.md) (used by 2 threat actors)
- [Cmstar](../tools/cmstar.md) (used by 1 threat actors)
- [Pylot](../tools/pylot.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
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
- **[BBSRAT](../tools/bbsrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Roaming Tiger](../actors/roaming-tiger.md)
- **[Byeby](../tools/byeby.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
- **[Enfal](../tools/enfal.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [PittyTiger, Pitty Panda](../actors/pittytiger-pitty-panda.md)
- **[Cmstar](../tools/cmstar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pylot](../tools/pylot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-08', 'activity': 'Digital Quartermaster Scenario Demonstrated in Attacks Against the Mongolian Government\nhttps://unit42.paloaltonetworks.com/digital-quartermaster-scenario-demonstrated-in-attacks-against-the-mongolian-government/'}
- {'date': '2017-06', 'activity': 'Threat Actors Target Government of Belarus Using CMSTAR Trojan\nhttps://unit42.paloaltonetworks.com/unit42-threat-actors-target-government-belarus-using-cmstar-trojan/'}
- {'date': '2020-03', 'activity': 'Vicious Panda: The COVID Campaign\nCheck Point Research discovered a new campaign against the Mongolian public sector, which takes advantage of the current Coronavirus scare, in order to deliver a previously unknown malware implant to the target.\nhttps://research.checkpoint.com/2020/vicious-panda-the-covid-campaign/'}

## Countries
- China

## Sectors
- Government

## References
- https://research.checkpoint.com/2020/vicious-panda-the-covid-campaign/

## Graph Relationships
- USES -> tool: `8-t-dropper`
- USES -> tool: `bbsrat`
- USES -> tool: `byeby`
- USES -> tool: `cmstar`
- USES -> tool: `enfal`
- USES -> tool: `pylot`
- RELATED_TO -> operation: `date-2015-08-activity-digital-quartermaster-scenario-demonstrated-in-attacks-agains-e105610948f4`
- RELATED_TO -> operation: `date-2017-06-activity-threat-actors-target-government-of-belarus-using-cmstar-troja-2641058e2e6b`
- RELATED_TO -> operation: `date-2020-03-activity-vicious-panda-the-covid-campaign-ncheck-point-research-discov-265336978c3c`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

