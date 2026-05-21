# Fxmsp

## Aliases
- ATK 134
- TAG-CR17

## Description
(AdvIntel) Throughout 2017 and 2018, Fxmsp established a network of trusted proxy resellers to promote their breaches on the criminal underground. Some of the known Fxmsp TTPs included accessing network environments via externally available remote desktop protocol (RDP) servers and exposed active directory.

Most recently, the actor claimed to have developed a credential-stealing botnet capable of infecting high-profile targets in order to exfiltrate sensitive usernames and passwords. Fxmsp has claimed that developing this botnet and improving its capabilities for stealing information from secured systems is their main goal.

## Motivation
- Financial gain

## Known Tools
- [RDP](../tools/rdp.md) (used by 3 threat actors)
- [exposed-ad](../tools/exposed-ad.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[RDP](../tools/rdp.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Achilles](../actors/achilles.md)
  - [Sweed](../actors/sweed.md)
- **[exposed-ad](../tools/exposed-ad.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-05', 'activity': 'Breaches of Three Major Anti-Virus Companies\nhttps://www.advanced-intel.com/blog/top-tier-russian-hacking-collective-claims-breaches-of-three-major-anti-virus-companies'}

## Countries
- Kazakhstan

## Sectors
- Aviation
- Education
- Energy
- Financial
- Food and Agriculture
- Government
- Manufacturing
- Retail
- Transportation

## References
- https://www.advanced-intel.com/blog/top-tier-russian-hacking-collective-claims-breaches-of-three-major-anti-virus-companies
- https://www.group-ib.com/resources/threat-research/fxmsp-report.html

## Graph Relationships
- USES -> tool: `rdp`
- USES -> tool: `exposed-ad`
- RELATED_TO -> operation: `date-2019-05-activity-breaches-of-three-major-anti-virus-companies-nhttps-www-advan-ed245956e846`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `government`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `kazakhstan`

