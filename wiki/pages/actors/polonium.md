# Polonium

## Aliases
- Plaid Rain
- Incendiary Jackal
- G1005

## Description
(Microsoft) MSTIC assesses with high confidence that POLONIUM represents an operational group based in Lebanon. We also assess with moderate confidence that the observed activity was coordinated with other actors affiliated with Iran’s Ministry of Intelligence and Security (MOIS), based primarily on victim overlap and commonality of tools and techniques. Such collaboration or direction from Tehran would align with a string of revelations since late 2020 that the Government of Iran is using third parties to carry out cyber operations on their behalf, likely to enhance Iran’s plausible deniability.

POLONIUM has targeted or compromised more than 20 organizations based in Israel and one intergovernmental organization with operations in Lebanon over the past three months. This actor has deployed unique tools that abuse legitimate cloud services for command and control (C2) across most of their victims. POLONIUM was observed creating and using legitimate OneDrive accounts, then utilizing those accounts as C2 to execute part of their attack operation.

## Motivation
- Information theft and espionage

## Known Tools
- [CreepyDrive](../tools/creepydrive.md) (used by 1 threat actors)
- [CreepySnail](../tools/creepysnail.md) (used by 1 threat actors)
- [DeepCreep](../tools/deepcreep.md) (used by 1 threat actors)
- [FlipCreep](../tools/flipcreep.md) (used by 1 threat actors)
- [MegaCreep](../tools/megacreep.md) (used by 1 threat actors)
- [PapaCreep](../tools/papacreep.md) (used by 1 threat actors)
- [TechnoCreep](../tools/technocreep.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[CreepyDrive](../tools/creepydrive.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CreepySnail](../tools/creepysnail.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DeepCreep](../tools/deepcreep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FlipCreep](../tools/flipcreep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MegaCreep](../tools/megacreep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PapaCreep](../tools/papacreep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TechnoCreep](../tools/technocreep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-09', 'activity': 'POLONIUM targets Israel with Creepy malware\nhttps://www.welivesecurity.com/2022/10/11/polonium-targets-israel-creepy-malware/\nhttps://www.deepinstinct.com/blog/polonium-apt-group-uncovering-new-elements'}

## Countries
- Lebanon

## Sectors
- Engineering
- Defense
- IT
- Manufacturing
- Media
- Telecommunications

## References
- https://www.microsoft.com/security/blog/2022/06/02/exposing-polonium-activity-and-infrastructure-targeting-israeli-organizations/

## Graph Relationships
- USES -> tool: `creepydrive`
- USES -> tool: `creepysnail`
- USES -> tool: `deepcreep`
- USES -> tool: `flipcreep`
- USES -> tool: `megacreep`
- USES -> tool: `papacreep`
- USES -> tool: `technocreep`
- RELATED_TO -> operation: `date-2022-09-activity-polonium-targets-israel-with-creepy-malware-nhttps-www-welive-bc6f8ecec797`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `lebanon`

