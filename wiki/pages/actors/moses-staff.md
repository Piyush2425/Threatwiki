# Moses Staff

## Aliases
- Abraham's Ax
- DEV-0500
- Cobalt Sapling
- Marigold Sandstorm
- Vengeful Kitten
- White Dev 95
- G1009

## Description
(Check Point) In September 2021, the hacker group MosesStaff began targeting Israeli organizations, joining a wave of attacks which was started about a year ago by the {{Parisite, Fox Kitten, Pioneer Kitten}} and {{Agrius}} attack groups. Those actors operated mainly for political reasons in attempt to create noise in the media and damage the country’s image, demanding money and conducting lengthy and public negotiations with the victims.

MosesStaff behaves differently. The group openly states that their motivation in attacking Israeli companies is to cause damage by leaking the stolen sensitive data and encrypting the victim’s networks, with no ransom demand. In the language of the attackers, their purpose is to “Fight against the resistance and expose the crimes of the Zionists in the occupied territories.”

## Motivation
- Sabotage and destruction

## Known Tools
- [DCSrv](../tools/dcsrv.md) (used by 1 threat actors)
- [PyDCrypt](../tools/pydcrypt.md) (used by 1 threat actors)
- [StrifeWater](../tools/strifewater.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DCSrv](../tools/dcsrv.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PyDCrypt](../tools/pydcrypt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StrifeWater](../tools/strifewater.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-11', 'activity': "Abraham's Ax Likely Linked to Moses Staff\nhttps://www.secureworks.com/blog/abrahams-ax-likely-linked-to-moses-staff"}

## Countries
- Iran

## Sectors
- Energy
- Financial
- Government
- Manufacturing
- Transportation
- Utilities

## References
- https://research.checkpoint.com/2021/mosesstaff-targeting-israeli-companies/
- https://www.cybereason.com/blog/strifewater-rat-iranian-apt-moses-staff-adds-new-trojan-to-ransomware-operations
- https://www.fortinet.com/blog/threat-research/guard-your-drive-from-driveguard
- https://www.timesofisrael.com/report-iran-hacked-israeli-cameras-a-year-ago-defense-officials-knew-didnt-act/

## Graph Relationships
- USES -> tool: `dcsrv`
- USES -> tool: `pydcrypt`
- USES -> tool: `strifewater`
- RELATED_TO -> operation: `date-2022-11-activity-abraham-s-ax-likely-linked-to-moses-staff-nhttps-www-securewo-50bb9fb1a849`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `utilities`
- OPERATES_IN -> country: `iran`

