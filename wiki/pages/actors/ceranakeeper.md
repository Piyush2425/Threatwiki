# CeranaKeeper

## Aliases
- None

## Description
(ESET) CeranaKeeper has been active since at least the beginning of 2022, mainly targeting governmental entities in Asian countries such as Thailand, Myanmar, the Philippines, Japan, and Taiwan; we believe it is aligned with China’s interests. The group’s relentless hunt for data is remarkable, with its attackers deploying a wide array of tools aimed at extracting as much information as possible from compromised networks. In the operation we analyzed, the group turned compromised machines into update servers, devised a novel technique using GitHub’s pull request and issue comment features to create a stealthy reverse shell, and deployed single-use harvesting components when collecting entire file trees.

CeranaKeeper seems to reuse tools from {{Mustang Panda, Bronze President}}.

## Motivation
- Information theft and espionage

## Known Tools
- [PUBLOAD](../tools/pubload.md) (used by 2 threat actors)
- [TONEINS](../tools/toneins.md) (used by 2 threat actors)
- [TONESHELL](../tools/toneshell.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[PUBLOAD](../tools/pubload.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- **[TONEINS](../tools/toneins.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- **[TONESHELL](../tools/toneshell.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)

## Related Groups
- None

## Operations
- {'date': '2023', 'activity': 'Separating the bee from the panda: CeranaKeeper making a beeline for Thailand\nhttps://www.welivesecurity.com/en/eset-research/separating-bee-panda-ceranakeeper-making-beeline-thailand/'}

## Countries
- China

## Sectors
- Government

## References
- https://web-assets.esetstatic.com/wls/en/papers/threat-reports/eset-apt-activity-report-q4-2023-q1-2024.pdf

## Graph Relationships
- USES -> tool: `pubload`
- USES -> tool: `toneins`
- USES -> tool: `toneshell`
- RELATED_TO -> operation: `date-2023-activity-separating-the-bee-from-the-panda-ceranakeeper-making-a-beeline-55d58d6401ac`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

