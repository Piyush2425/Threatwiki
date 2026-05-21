# TIDRONE

## Aliases
- None

## Description
(Trend Micro) Since the beginning of 2024, we have been receiving incident response cases from Taiwan. We track this unidentified threat cluster as TIDRONE. Our research reveals that the threat actors have shown significant interest in military-related industry chains, particularly in the manufacturers of drones. Furthermore, telemetry from VirusTotal indicates that the targeted countries are varied; thus, everyone should stay vigilant of this threat.

## Motivation
- Information theft and espionage

## Known Tools
- [CLNTEND](../tools/clntend.md) (used by 1 threat actors)
- [CXCLNT](../tools/cxclnt.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[CLNTEND](../tools/clntend.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CXCLNT](../tools/cxclnt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024', 'activity': 'Analysis on the Case of TIDRONE Threat Actor’s Attacks on Korean Companies\nhttps://asec.ahnlab.com/en/85119/'}

## Countries
- [Unknown]

## Sectors
- Defense
- Telecommunications

## References
- https://www.trendmicro.com/en_us/research/24/i/tidrone-targets-military-and-satellite-industries-in-taiwan.html

## Graph Relationships
- USES -> tool: `clntend`
- USES -> tool: `cxclnt`
- RELATED_TO -> operation: `date-2024-activity-analysis-on-the-case-of-tidrone-threat-actor-s-attacks-on-korean-0526d29b6628`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

