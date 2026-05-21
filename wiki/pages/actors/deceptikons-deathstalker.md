# Deceptikons, DeathStalker

## Aliases
- Deceptikons
- DeathStalker

## Description
(Kaspersky) In this blog post, we’ll be focusing on DeathStalker: a unique threat group that appears to target law firms and companies in the financial sector (although we’ve occasionally seen them in other verticals as well). As far as we can tell, this actor isn’t motivated by financial gain. They don’t deploy ransomware, steal payment information to resell it, or engage in any type of activity commonly associated with the cybercrime underworld. Their interest in gathering sensitive business information leads us to believe that DeathStalker is a group of mercenaries offering hacking-for-hire services, or acting as some sort of information broker in financial circles.

DeathStalker first came to our attention through a PowerShell-based implant called Powersing. By unraveling this thread, we were able to identify activities dating back to 2018, and possibly even 2012.

There is activity overlap with {{Evilnum}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Evilnum](../tools/evilnum.md) (used by 2 threat actors)
- [Janicab](../tools/janicab.md) (used by 1 threat actors)
- [PowerPepper](../tools/powerpepper.md) (used by 1 threat actors)
- [Powersing](../tools/powersing.md) (used by 1 threat actors)
- [VileRAT](../tools/vilerat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Evilnum](../tools/evilnum.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
- **[Janicab](../tools/janicab.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PowerPepper](../tools/powerpepper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Powersing](../tools/powersing.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VileRAT](../tools/vilerat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020', 'activity': 'DeathStalker targets legal entities with new Janicab variant\nhttps://securelist.com/deathstalker-targets-legal-entities-with-new-janicab-variant/108131/'}
- {'date': '2020-05', 'activity': 'Meet PowerPepper: the spicy implant that your bland scripts setup needed\nhttps://securelist.com/what-did-deathstalker-hide-between-two-ferns/99616/'}
- {'date': '2020-06', 'activity': 'VileRAT: DeathStalker’s continuous strike at foreign and cryptocurrency exchanges\nhttps://securelist.com/vilerat-deathstalkers-continuous-strike/107075/'}

## Countries
- [Unknown]

## Sectors
- Financial
- law firms

## References
- https://securelist.com/deathstalker-mercenary-triumvirate/98177/
- https://securelist.com/apt-trends-report-q2-2020/97937/

## Graph Relationships
- USES -> tool: `evilnum`
- USES -> tool: `janicab`
- USES -> tool: `powerpepper`
- USES -> tool: `powersing`
- USES -> tool: `vilerat`
- RELATED_TO -> operation: `date-2020-activity-deathstalker-targets-legal-entities-with-new-janicab-variant-nht-1be892d7b8b6`
- RELATED_TO -> operation: `date-2020-05-activity-meet-powerpepper-the-spicy-implant-that-your-bland-scripts-se-c81e9a8a190e`
- RELATED_TO -> operation: `date-2020-06-activity-vilerat-deathstalker-s-continuous-strike-at-foreign-and-crypt-35b9f197fd59`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `law-firms`
- OPERATES_IN -> country: `unknown`

