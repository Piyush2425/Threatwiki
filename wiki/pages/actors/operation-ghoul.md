# Operation Ghoul

## Aliases
- None

## Description
(Kaspersky) Kaspersky Lab has observed new waves of attacks that started on the 8th and the 27th of June 2016. These have been highly active in the Middle East region and unveiled ongoing targeted attacks in multiple regions. The attackers try to lure targets through spear phishing emails that include compressed executables. The malware collects all data such as passwords, keystrokes and screenshots, then sends it to the attackers.

We found that the group behind this campaign targeted mainly industrial, engineering and manufacturing organizations in more than 30 countries. In total, over 130 organizations have been identified as victims of this campaign. Using the Kaspersky Security Network (KSN) and artifacts from malware files and attack sites, we were able to trace the attacks back to March 2015. Noteworthy is that since the beginning of their activities, the attackers’ motivations are apparently financial, whether through the victims’ banking accounts or through selling their intellectual property to interested parties, most infiltrated victim organizations are considered SMBs (Small to Medium size businesses, 30-300 employees), the utilization of commercial off-the-shelf malware makes the attribution of the attacks more difficult.

## Motivation
- Information theft and espionage

## Known Tools
- [OpGhoul](../tools/opghoul.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[OpGhoul](../tools/opghoul.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Education
- Engineering
- Industrial
- Manufacturing
- IT
- Pharmaceutical
- Shipping and Logistics
- Tourism and Trading

## References
- https://securelist.com/operation-ghoul-targeted-attacks-on-industrial-and-engineering-organizations/75718/

## Graph Relationships
- USES -> tool: `opghoul`
- TARGETS -> sector: `education`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `it`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `tourism-and-trading`
- OPERATES_IN -> country: `unknown`

