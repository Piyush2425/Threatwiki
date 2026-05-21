# TA551, Shathak

## Aliases
- TA551
- Gold Cabin
- Shathak
- Monster Libra
- G0127

## Description
(Palo Alto) TA551 (also known as Shathak) is an email-based malware distribution campaign that often targets English-speaking victims. The campaign discussed in this blog has targeted German, Italian and Japanese speakers. TA551 has historically pushed different families of information-stealing malware like Ursnif and Valak. After mid-July 2020, this campaign has exclusively pushed IcedID malware, another information stealer.

## Motivation
- Financial gain

## Known Tools
- [BokBot](../tools/bokbot.md) (used by 3 threat actors)
- [Gozi](../tools/gozi.md) (used by 1 threat actors)
- [Sliver](../tools/sliver.md) (used by 1 threat actors)
- [Valak](../tools/valak.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BokBot](../tools/bokbot.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Lunar Spider](../actors/lunar-spider.md)
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
- **[Gozi](../tools/gozi.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sliver](../tools/sliver.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Valak](../tools/valak.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-10', 'activity': 'TA551 Uses ‘SLIVER’ Red Team Tool in New Activity\nhttps://www.proofpoint.com/us/blog/security-briefs/ta551-uses-sliver-red-team-tool-new-activity'}
- {'date': '2021-01', 'activity': 'From IcedID to Domain Compromise\nhttps://www.cybereason.com/blog/threat-analysis-from-icedid-to-domain-compromise'}

## Countries
- Russia

## Sectors
- None

## References
- https://unit42.paloaltonetworks.com/ta551-shathak-icedid/
- https://unit42.paloaltonetworks.com/valak-evolution/
- https://github.com/pan-unit42/iocs/tree/master/TA551

## Graph Relationships
- USES -> tool: `bokbot`
- USES -> tool: `gozi`
- USES -> tool: `sliver`
- USES -> tool: `valak`
- RELATED_TO -> operation: `date-2021-10-activity-ta551-uses-sliver-red-team-tool-in-new-activity-nhttps-www-pr-1a69b1dae25f`
- RELATED_TO -> operation: `date-2021-01-activity-from-icedid-to-domain-compromise-nhttps-www-cybereason-com-bl-a2063cda20c1`
- OPERATES_IN -> country: `russia`

