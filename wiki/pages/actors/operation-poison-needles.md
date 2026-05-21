# Operation Poison Needles

## Aliases
- None

## Description
(Qihoo 360) On the evening of November 29, 2018, shortly after the break-out of the Kerch Strait Incident, 360 Advanced Threat Response Team was the first security team to discover the APT attack against the FSBI “Polyclinic No.2” affiliated to the Presidential Administration of Russia. The lure document used to initiate the attack was a carefully forged employee questionnaire, which exploited the latest Flash 0day vulnerability CVE-2018-15982 and a customized Trojan with self-destruction function. All the technical details indicate that the APT group is determined to compromise the target at any price, but at the same time, it is also very cautious.

## Motivation
- Information theft and espionage

## Known Tools
- [0-day-flash-exploit](../tools/0-day-flash-exploit.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[0-day-flash-exploit](../tools/0-day-flash-exploit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Ukraine

## Sectors
- Healthcare

## References
- http://blogs.360.cn/post/PoisonNeedles_CVE-2018-15982_EN

## Graph Relationships
- USES -> tool: `0-day-flash-exploit`
- TARGETS -> sector: `healthcare`
- OPERATES_IN -> country: `ukraine`

