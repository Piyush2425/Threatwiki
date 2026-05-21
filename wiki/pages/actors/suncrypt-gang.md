# SunCrypt Gang

## Aliases
- None

## Description
(Acronis) This ransomware family was first spotted in October 2019, but it was not very active at that time. The group behind it was independent in the beginning, but they recently joined the so-called Maze cartel – combining forces to rob individuals and companies around the world.

## Motivation
- Financial gain

## Known Tools
- [WARPRISM](../tools/warprism.md) (used by 3 threat actors)
- [SunCrypt](../tools/suncrypt.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[WARPRISM](../tools/warprism.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [UNC2447](../actors/unc2447.md)
- **[SunCrypt](../tools/suncrypt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020-05', 'activity': 'MU Health Care Phishing Attack Impacts 5,000 Patients\nhttps://www.hipaajournal.com/mu-health-care-phishing-attack-impacts-5000-patients/'}
- {'date': '2020-08', 'activity': 'SunCrypt Ransomware shuts down North Carolina school district\nhttps://www.bleepingcomputer.com/news/security/suncrypt-ransomware-shuts-down-north-carolina-school-district/'}
- {'date': '2020-08', 'activity': 'SunCrypt Ransomware sheds light on the Maze ransomware cartel\nhttps://www.bleepingcomputer.com/news/security/suncrypt-ransomware-sheds-light-on-the-maze-ransomware-cartel/'}
- {'date': '2020-09', 'activity': 'University Hospital New Jersey hit by SunCrypt ransomware, data leaked\nhttps://www.bleepingcomputer.com/news/security/university-hospital-new-jersey-hit-by-suncrypt-ransomware-data-leaked/'}
- {'date': '2020-09', 'activity': 'Ransomware gangs add DDoS attacks to their extortion arsenal\nhttps://www.bleepingcomputer.com/news/security/ransomware-gangs-add-ddos-attacks-to-their-extortion-arsenal/'}
- {'date': '2020-10', 'activity': 'Ransomware gang attacks Texas unit of global steel conglomerate\nhttps://itwire.com/security/ransomware-gang-attacks-texas-unit-of-global-steel-conglomerate.html'}

## Countries
- [Unknown]

## Sectors
- None

## References
- https://www.acronis.com/en-us/blog/posts/suncrypt-adopts-attacking-techniques-netwalker-and-maze-ransomware

## Graph Relationships
- USES -> tool: `suncrypt`
- USES -> tool: `warprism`
- RELATED_TO -> operation: `date-2020-05-activity-mu-health-care-phishing-attack-impacts-5-000-patients-nhttps-24bfc9d14abd`
- RELATED_TO -> operation: `date-2020-08-activity-suncrypt-ransomware-shuts-down-north-carolina-school-district-d4a1af1621b0`
- RELATED_TO -> operation: `date-2020-08-activity-suncrypt-ransomware-sheds-light-on-the-maze-ransomware-cartel-934f519ca661`
- RELATED_TO -> operation: `date-2020-09-activity-university-hospital-new-jersey-hit-by-suncrypt-ransomware-dat-34abc51e3fd0`
- RELATED_TO -> operation: `date-2020-09-activity-ransomware-gangs-add-ddos-attacks-to-their-extortion-arsenal-87a7bd8b7a04`
- RELATED_TO -> operation: `date-2020-10-activity-ransomware-gang-attacks-texas-unit-of-global-steel-conglomera-8b0951cec67b`
- OPERATES_IN -> country: `unknown`

