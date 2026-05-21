# CloudSorcerer

## Aliases
- None

## Description
(Kaspersky) In May 2024, we discovered a new advanced persistent threat (APT) targeting Russian government entities that we dubbed CloudSorcerer. It’s a sophisticated cyberespionage tool used for stealth monitoring, data collection, and exfiltration via Microsoft Graph, Yandex Cloud, and Dropbox cloud infrastructure. The malware leverages cloud resources as its command and control (C2) servers, accessing them through APIs using authentication tokens. Additionally, CloudSorcerer uses GitHub as its initial C2 server.

CloudSorcerer’s modus operandi is reminiscent of the CloudWizard APT ({{Bad Magic, RedStinger}}) that we reported on in 2023. However, the malware code is completely different. We presume that CloudSorcerer is a new actor that has adopted a similar method of interacting with public cloud services.

## Motivation
- Information theft and espionage

## Known Tools
- [GrewApacha](../tools/grewapacha.md) (used by 2 threat actors)
- [PlugY](../tools/plugy.md) (used by 1 threat actors)
- [The CloudSorcerer](../tools/the-cloudsorcerer.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[GrewApacha](../tools/grewapacha.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
- **[PlugY](../tools/plugy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[The CloudSorcerer](../tools/the-cloudsorcerer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-07', 'activity': 'Operation “EastWind”\nEastWind campaign: new CloudSorcerer attacks on government organizations in Russia\nhttps://securelist.com/eastwind-apt-campaign/113345/'}

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://securelist.com/cloudsorcerer-new-apt-cloud-actor/113056/

## Graph Relationships
- USES -> tool: `grewapacha`
- USES -> tool: `plugy`
- USES -> tool: `the-cloudsorcerer`
- RELATED_TO -> operation: `date-2024-07-activity-operation-eastwind-neastwind-campaign-new-cloudsorcerer-attac-d8bea4a598cb`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

