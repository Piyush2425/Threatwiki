# Operation SalmonSlalom

## Aliases
- None

## Description
(Kaspersky) A Kaspersky ICS CERT investigation uncovered a cyberthreat specifically targeting various industrial organizations in the Asia-Pacific region. The threat was orchestrated by attackers using legitimate Chinese cloud content delivery network (CDN) myqcloud and the Youdao Cloud Notes service as part of their attack infrastructure. The attackers employed a sophisticated multi-stage payload delivery framework to ensure evasion of detection. Their techniques included the use of a native file hosting CDN, publicly available packers for sample encryption, dynamic changes in command and control (C2) addresses, a CDN hosting the payload, and the use of DLL sideloading.

## Motivation
- Information theft and espionage

## Known Tools
- [FatalRAT](../tools/fatalrat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FatalRAT](../tools/fatalrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Construction
- Financial
- Government
- Healthcare
- IT
- Manufacturing
- Telecommunications

## References
- https://ics-cert.kaspersky.com/publications/reports/2025/02/24/fatalrat-attacks-in-apac-backdoor-delivered-via-an-overly-long-infection-chain-to-chinese-speaking-targets/

## Graph Relationships
- USES -> tool: `fatalrat`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

