# Tropical Scorpius, RomCom

## Aliases
- Tropical Scorpius
- RomCom
- Void Rabisu
- DEV-0978
- Storm-0671
- Storm-0978
- UNC2596
- CIGAR
- UAC-0180
- TA829

## Description
(Palo Alto) The most recent Unit 42 Ransomware Threat Report includes observations of Cuba Ransomware impacting 33 organizations. As of July 2022, Tropical Scorpius has used Cuba Ransomware to impact 27 additional organizations across multiple vectors, such as Professional and Legal Services, State and Local Government, Manufacturing, Transportation and Logistics, Wholesale and Retail, Real Estate, Financial Services, Health Care, High Technology, Utilities and Energy, Construction, and Education. A total of 60 organizations were exposed by this ransomware gang on its leak site since the group first surfaced in 2019.

## Motivation
- Information theft and espionage
- Financial gain

## Known Tools
- [Cuba](../tools/cuba.md) (used by 1 threat actors)
- [Industrial Spy](../tools/industrial-spy.md) (used by 1 threat actors)
- [ROMCOM RAT](../tools/romcom-rat.md) (used by 1 threat actors)
- [Underground](../tools/underground.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cuba](../tools/cuba.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Industrial Spy](../tools/industrial-spy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ROMCOM RAT](../tools/romcom-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Underground](../tools/underground.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-07', 'activity': 'Unattributed RomCom Threat Actor Spoofing Popular Apps Now Hits Ukrainian Militaries\nhttps://blogs.blackberry.com/en/2022/10/unattributed-romcom-threat-actor-spoofing-popular-apps-now-hits-ukrainian-militaries'}
- {'date': '2022-11', 'activity': 'RomCom Threat Actor Abuses KeePass and SolarWinds to Target Ukraine and Potentially the United Kingdom\nhttps://blogs.blackberry.com/en/2022/11/romcom-spoofing-solarwinds-keepass'}
- {'date': '2023-02', 'activity': 'Void Rabisu’s Use of RomCom Backdoor Shows a Growing Shift in Threat Actors’ Goals\nhttps://www.trendmicro.com/en_us/research/23/e/void-rabisu-s-use-of-romcom-backdoor-shows-a-growing-shift-in-th.html'}
- {'date': '2023-06', 'activity': 'Storm-0978 attacks reveal financial and espionage motives\nhttps://www.microsoft.com/en-us/security/blog/2023/07/11/storm-0978-attacks-reveal-financial-and-espionage-motives/'}
- {'date': '2023-06', 'activity': 'Void Rabisu Targets Female Political Leaders with New Slimmed-Down ROMCOM Variant\nhttps://www.trendmicro.com/en_us/research/23/j/void-rabisu-targets-female-leaders-with-new-romcom-variant.html'}
- {'date': '2023-07', 'activity': "RomCom Threat Actor Suspected of Targeting Ukraine's NATO Membership Talks at the NATO Summit\nhttps://blogs.blackberry.com/en/2023/07/romcom-targets-ukraine-nato-membership-talks-at-nato-summit"}
- {'date': '2024-10', 'activity': 'RomCom exploits Firefox and Windows zero days in the wild\nhttps://www.welivesecurity.com/en/eset-research/romcom-exploits-firefox-and-windows-zero-days-in-the-wild/'}

## Countries
- Russia

## Sectors
- Construction
- Education
- Energy
- Financial
- Government
- Healthcare
- High-Tech
- Manufacturing
- Shipping and Logistics
- Transportation

## References
- https://unit42.paloaltonetworks.com/cuba-ransomware-tropical-scorpius/
- https://thehackernews.com/2025/04/nebulous-mantis-targets-nato-linked.html
- https://www.proofpoint.com/us/blog/threat-insight/10-things-i-hate-about-attribution-romcom-vs-transferloader

## Graph Relationships
- USES -> tool: `cuba`
- USES -> tool: `industrial-spy`
- USES -> tool: `romcom-rat`
- USES -> tool: `underground`
- RELATED_TO -> operation: `date-2022-07-activity-unattributed-romcom-threat-actor-spoofing-popular-apps-now-hi-f9822703130f`
- RELATED_TO -> operation: `date-2022-11-activity-romcom-threat-actor-abuses-keepass-and-solarwinds-to-target-u-65eadd5978cd`
- RELATED_TO -> operation: `date-2023-02-activity-void-rabisu-s-use-of-romcom-backdoor-shows-a-growing-shift-in-0e5209c43784`
- RELATED_TO -> operation: `date-2023-06-activity-storm-0978-attacks-reveal-financial-and-espionage-motives-nht-6271aec388e6`
- RELATED_TO -> operation: `date-2023-06-activity-void-rabisu-targets-female-political-leaders-with-new-slimmed-318813337fdf`
- RELATED_TO -> operation: `date-2023-07-activity-romcom-threat-actor-suspected-of-targeting-ukraine-s-nato-mem-1624033d4f26`
- RELATED_TO -> operation: `date-2024-10-activity-romcom-exploits-firefox-and-windows-zero-days-in-the-wild-nht-b0c764d9db68`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `russia`

