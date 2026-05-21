# Earth Longzhi

## Aliases
- None

## Description
A subgroup of {{APT 41}}.

(Trend Micro) In early 2022, we investigated an incident that compromised a company in Taiwan. The malware used in the incident was a simple but custom Cobalt Strike loader. After further investigation, however, we found incidents targeting multiple regions using a similar Cobalt Strike loader. While analyzing code similarities and tactics, techniques, and procedures (TTPs), we discovered that the actor behind this attack has been active since 2020. After clustering each intrusion, we concluded that the threat actor is a new subgroup of advanced persistent threat (APT) group APT41 that we call Earth Longzhi.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [BigpipeLoader](../tools/bigpipeloader.md) (used by 1 threat actors)
- [CroxLoader](../tools/croxloader.md) (used by 1 threat actors)
- [MultiPipeLoader](../tools/multipipeloader.md) (used by 1 threat actors)
- [OutLoader](../tools/outloader.md) (used by 1 threat actors)
- [Symatic Loader](../tools/symatic-loader.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[BigpipeLoader](../tools/bigpipeloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CroxLoader](../tools/croxloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MultiPipeLoader](../tools/multipipeloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OutLoader](../tools/outloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Symatic Loader](../tools/symatic-loader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023-04', 'activity': 'Attack on Security Titans: Earth Longzhi Returns With New Tricks\nhttps://www.trendmicro.com/en_us/research/23/e/attack-on-security-titans-earth-longzhi-returns-with-new-tricks.html'}

## Countries
- China

## Sectors
- Aviation
- Defense
- Education
- Financial
- Government
- Healthcare

## References
- https://www.trendmicro.com/en_us/research/22/k/hack-the-real-box-apt41-new-subgroup-earth-longzhi.html

## Graph Relationships
- USES -> tool: `bigpipeloader`
- USES -> tool: `cobalt-strike`
- USES -> tool: `croxloader`
- USES -> tool: `multipipeloader`
- USES -> tool: `outloader`
- USES -> tool: `symatic-loader`
- RELATED_TO -> operation: `date-2023-04-activity-attack-on-security-titans-earth-longzhi-returns-with-new-tric-891ed2411e2b`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- OPERATES_IN -> country: `china`

