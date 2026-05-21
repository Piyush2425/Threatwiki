# Domestic Kitten

## Aliases
- APT-C-50
- Bouncing Golf
- G0097

## Description
(Check Point) Recent investigations by Check Point researchers reveal an extensive and targeted attack that has been taking place since 2016 and, until now, has remained under the radar due to the artful deception of its attackers towards their targets. Through the use of mobile applications, those behind the attack use fake decoy content to entice their victims to download such applications, which are in fact loaded with spyware, to then collect sensitive information about them. Interestingly, these targets include Kurdish and Turkish natives and ISIS supporters. Most interesting of all, though, is that all these targets are actually Iranians citizens.

Considering the nature of the target, the data collected about these groups provides those behind the campaign with highly valuable information that will no doubt be leveraged in further future action against them. Indeed, the malware collects data including contact lists stored on the victim’s mobile device, phone call records, SMS messages, browser history and bookmarks, geo-location of the victim, photos, surrounding voice recordings and more.

The targets are Kurdish and Turkish natives and ISIS supporters.

## Motivation
- Information theft and espionage

## Known Tools
- [FurBall](../tools/furball.md) (used by 1 threat actors)
- [GolfSpy](../tools/golfspy.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FurBall](../tools/furball.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GolfSpy](../tools/golfspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-06', 'activity': 'Mobile Campaign ‘Bouncing Golf’ Affects Middle East\nhttps://www.trendmicro.com/en_us/research/19/f/mobile-cyberespionage-campaign-bouncing-golf-affects-middle-east.html'}
- {'date': '2020-11', 'activity': 'This operation consists of 10 unique campaigns, which have targeted over 1,200 individuals with more than 600 successful infections.  It includes 4 currently active campaigns, the most recent of which began in November 2020.\nhttps://research.checkpoint.com/2021/domestic-kitten-an-inside-look-at-the-iranian-surveillance-operations/'}
- {'date': '2022-10', 'activity': 'Domestic Kitten campaign spying on Iranian citizens with new FurBall malware\nhttps://www.welivesecurity.com/2022/10/20/domestic-kitten-campaign-spying-iranian-citizens-furball-malware/'}

## Countries
- Iran

## Sectors
- None

## References
- https://research.checkpoint.com/domestic-kitten-an-iranian-surveillance-operation/

## Graph Relationships
- USES -> tool: `furball`
- USES -> tool: `golfspy`
- RELATED_TO -> operation: `date-2019-06-activity-mobile-campaign-bouncing-golf-affects-middle-east-nhttps-www-cef1379e8045`
- RELATED_TO -> operation: `date-2020-11-activity-this-operation-consists-of-10-unique-campaigns-which-have-tar-f25d58edab3f`
- RELATED_TO -> operation: `date-2022-10-activity-domestic-kitten-campaign-spying-on-iranian-citizens-with-new-150d9b60fd02`
- OPERATES_IN -> country: `iran`

