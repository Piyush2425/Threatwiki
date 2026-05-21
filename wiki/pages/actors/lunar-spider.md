# Lunar Spider

## Aliases
- Gold SwathMore

## Description
Lunar Spider is reportedly associated with {{Wizard Spider, Gold Blackburn}}.

(CrowdStrike) On March 17, 2019, CrowdStrike Intelligence observed the use of a new BokBot (developed and operated by Lunar Spider) proxy module in conjunction with TrickBot (developed and operated by Wizard Spider), which may provide Wizard Spider with additional tools to steal sensitive information and conduct fraudulent wire transfers. This activity also provides further evidence to support the existence of a flourishing relationship between these two actors.

BokBot has been observed to be distributed via Emotet (operated by {{Mummy Spider, TA542}}) and Smoke Loader (operated by Smoky Spider).

BokBot itself has been observed to distribute TrickBot ({{Wizard Spider, Gold Blackburn}}) and TinyLoader ({{Tiny Spider}}).

## Motivation
- Financial crime

## Known Tools
- [BokBot](../tools/bokbot.md) (used by 3 threat actors)
- [Vawtrak](../tools/vawtrak.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[BokBot](../tools/bokbot.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
  - [TA551, Shathak](../actors/ta551-shathak.md)
- **[Vawtrak](../tools/vawtrak.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Financial

## References
- https://www.crowdstrike.com/blog/sin-ful-spiders-wizard-spider-and-lunar-spider-sharing-the-same-web/
- https://www.crowdstrike.com/blog/wizard-spider-lunar-spider-shared-proxy-module/

## Graph Relationships
- USES -> tool: `bokbot`
- USES -> tool: `vawtrak`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

