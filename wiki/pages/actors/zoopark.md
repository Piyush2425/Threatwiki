# ZooPark

## Aliases
- TG-2884
- Cobalt Juno
- APT-C-38
- Saber Lion

## Description
(Kaspersky) ZooPark is a cyberespionage operation that has been focusing on Middle Eastern targets since at least June 2015. The threat actors behind ZooPark infect Android devices using several generations of malware we label from v1-v4, with v4 being the most recent version deployed in 2017.

The preferred infection vector for ZooPark is waterhole attacks. We found several news websites that have been hacked by the attackers to redirect visitors to a downloading site that serves malicious APKs. Some of the themes observed in campaign include “Kurdistan referendum”, “TelegramGroups” and “Alnaharegypt news”, among others.

Target profile has evolved during the last years of campaign, focusing on victims in Egypt, Jordan, Morocco, Lebanon and Iran.

## Motivation
- Information theft and espionage

## Known Tools
- [ZooPark](../tools/zoopark.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ZooPark](../tools/zoopark.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Media
- United Nations Relief and Works Agency for Palestine Refugees in the Near East (UNRWA) in Amman, Jordan

## References
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/05/24122414/ZooPark_for_public_final_edited.pdf

## Graph Relationships
- USES -> tool: `zoopark`
- TARGETS -> sector: `media`
- TARGETS -> sector: `united-nations-relief-and-works-agency-for-palestine-refugees-in-the-near-east-unrw-fb44d940971b`
- OPERATES_IN -> country: `unknown`

