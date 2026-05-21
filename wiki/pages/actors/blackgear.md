# Blackgear

## Aliases
- Topgear

## Description
(Trend Micro) Blackgear is an espionage campaign which has targeted users in Taiwan for many years. Multiple papers and talks have been released covering this campaign, which used the ELIRKS backdoor when it was first discovered in 2012. It is known for using blogs and microblogging services to hide the location of its actual command-and-control (C&C) servers. This allows an attacker to change the C&C server used quickly by changing the information in these posts.

Like most campaigns, Blackgear has evolved over time. Our research indicates that it has started targeting Japanese users. Two things led us to this conclusion: first, the fake documents that are used as part of its infection routines are now in Japanese. Secondly, it is now using blogging sites and microblogging services based in Japan for its C&C activity.

## Motivation
- Information theft and espionage

## Known Tools
- [Elirks](../tools/elirks.md) (used by 3 threat actors)
- [Comnie](../tools/comnie.md) (used by 1 threat actors)
- [Protux](../tools/protux.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Elirks](../tools/elirks.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Scarlet Mimic](../actors/scarlet-mimic.md)
- **[Comnie](../tools/comnie.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Protux](../tools/protux.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-07', 'activity': 'Resurfaces, Abuses Social Media for C&C Communication\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/blackgear-cyberespionage-campaign-resurfaces-abuses-social-media-for-cc-communication/'}

## Countries
- China

## Sectors
- None

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/blackgear-espionage-campaign-evolves-adds-japan-target-list/

## Graph Relationships
- USES -> tool: `comnie`
- USES -> tool: `elirks`
- USES -> tool: `protux`
- RELATED_TO -> operation: `date-2018-07-activity-resurfaces-abuses-social-media-for-c-c-communication-nhttps-b-939bee970a67`
- OPERATES_IN -> country: `china`

