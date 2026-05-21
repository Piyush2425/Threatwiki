# Scarab

## Aliases
- UAC-0026

## Description
(Symantec) A group of attackers, which we call Scarab, has been performing highly targeted attacks against particular Russian-speaking individuals both inside and outside of Russia since at least January 2012. In each campaign, the attackers typically target a small amount of individuals—rather than enterprises or governments—using economic, military, topical, or generic lures. On average, less than ten unique computers are infected per month and there is no indication that the attackers are trying to spread through the victim’s local network, suggesting that Scarab’s campaigns are extremely targeted in nature.

## Motivation
- Information theft and espionage

## Known Tools
- [Scieron](../tools/scieron.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Scieron](../tools/scieron.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Bookworm](../actors/bookworm.md)

## Related Groups
- None

## Operations
- {'date': '2022-03', 'activity': 'Chinese Threat Actor Scarab Targeting Ukraine\nhttps://www.sentinelone.com/labs/chinese-threat-actor-scarab-targeting-ukraine/'}

## Countries
- China

## Sectors
- None

## References
- https://web.archive.org/web/20150124025612/http:/www.symantec.com:80/connect/blogs/scarab-attackers-took-aim-select-russian-targets-2012

## Graph Relationships
- USES -> tool: `scieron`
- RELATED_TO -> operation: `date-2022-03-activity-chinese-threat-actor-scarab-targeting-ukraine-nhttps-www-sent-d36666507355`
- OPERATES_IN -> country: `china`

