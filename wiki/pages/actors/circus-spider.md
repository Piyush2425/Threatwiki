# Circus Spider

## Aliases
- None

## Description
(Carbon Black) MailTo is a ransomware variant that has recently been reported to have been part of a targeted attack against Toll Group, an Australian freight and logistics company. This ransomware makes no attempt to remain stealthy, and quickly encrypts the user’s data as soon as the ransomware is launched. Once the encryption phase completes, the encrypted files are renamed to contain the word “mailto”, which is where the name originated from.

## Motivation
- Financial gain

## Known Tools
- [NetWalker](../tools/netwalker.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[NetWalker](../tools/netwalker.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020-02', 'activity': 'Ransomware Attack Hinders Toll Group Operations\nhttps://threatpost.com/ransomware-attack-hinders-toll-group-operations/152552/'}
- {'date': '2020-03', 'activity': 'Netwalker Ransomware Infecting Users via Coronavirus Phishing\nhttps://www.bleepingcomputer.com/news/security/netwalker-ransomware-infecting-users-via-coronavirus-phishing/'}
- {'date': '2020-03', 'activity': 'Spanish hospitals targeted with coronavirus-themed phishing lures in Netwalker ransomware attacks\nhttps://www.computing.co.uk/news/4012969/hospitals-coronavirus-ransomware'}
- {'date': '2020-05', 'activity': 'Michigan State University hit by ransomware gang\nhttps://www.zdnet.com/article/michigan-state-university-hit-by-ransomware-gang/'}
- {'date': '2020-05', 'activity': 'Ransomware recruits affiliates with huge payouts, automated leaks\nhttps://www.bleepingcomputer.com/news/security/ransomware-recruits-affiliates-with-huge-payouts-automated-leaks/'}
- {'date': '2020-06', 'activity': 'Netwalker ransomware continues assault on US colleges, hits UCSF\nhttps://www.bleepingcomputer.com/news/security/netwalker-ransomware-continues-assault-on-us-colleges-hits-ucsf/'}
- {'date': '2020-06', 'activity': "Philadelphia-area health system says it 'isolated' a malware attack\nhttps://www.cyberscoop.com/crozer-keystone-cyber-attack-netwalker-ransomware/"}
- {'date': '2020-07', 'activity': 'Netwalker Ransomware Stole Data After Targeting Lorien Health Services\nhttps://latesthackingnews.com/2020/07/23/netwalker-ransomware-stole-data-after-targeting-lorien-health-services/'}
- {'date': '2020-09', 'activity': "Netwalker ransomware hits Pakistan's largest private power utility\nhttps://www.bleepingcomputer.com/news/security/netwalker-ransomware-hits-pakistans-largest-private-power-utility/"}
- {'date': '2020-09', 'activity': 'Netwalker ransomware hits Argentinian government, demands $4 million\nhttps://www.bleepingcomputer.com/news/security/netwalker-ransomware-hits-argentinian-government-demands-4-million/'}
- {'date': '2020-09', 'activity': 'Cyber threat startup Cygilant hit by ransomware\nhttps://techcrunch.com/2020/09/03/cygilant-ransomware/'}
- {'date': '2020-09', 'activity': 'Equinix data center giant hit by Netwalker Ransomware, $4.5M ransom\nhttps://www.bleepingcomputer.com/news/security/equinix-data-center-giant-hit-by-netwalker-ransomware-45m-ransom/'}
- {'date': '2020-10', 'activity': 'Enel Group hit by ransomware again, Netwalker demands $14 million\nhttps://www.bleepingcomputer.com/news/security/enel-group-hit-by-ransomware-again-netwalker-demands-14-million/'}

## Countries
- [Unknown]

## Sectors
- Education
- Energy
- Government
- Healthcare
- Manufacturing
- Shipping and Logistics
- Transportation

## References
- https://www.carbonblack.com/blog/threat-analysis-unit-tau-threat-intelligence-notification-mailto-netwalker-ransomware/
- https://blog.chainalysis.com/reports/netwalker-ransomware-disruption-arrest

## Graph Relationships
- USES -> tool: `netwalker`
- RELATED_TO -> operation: `date-2020-02-activity-ransomware-attack-hinders-toll-group-operations-nhttps-threat-4bd0b2866295`
- RELATED_TO -> operation: `date-2020-03-activity-netwalker-ransomware-infecting-users-via-coronavirus-phishing-260e8e121ed0`
- RELATED_TO -> operation: `date-2020-03-activity-spanish-hospitals-targeted-with-coronavirus-themed-phishing-l-6817635058cd`
- RELATED_TO -> operation: `date-2020-05-activity-michigan-state-university-hit-by-ransomware-gang-nhttps-www-z-cb9b9faf8c77`
- RELATED_TO -> operation: `date-2020-05-activity-ransomware-recruits-affiliates-with-huge-payouts-automated-le-85709d530ce4`
- RELATED_TO -> operation: `date-2020-06-activity-netwalker-ransomware-continues-assault-on-us-colleges-hits-uc-c197ec567f42`
- RELATED_TO -> operation: `date-2020-06-activity-philadelphia-area-health-system-says-it-isolated-a-malware-at-3403414cd3b9`
- RELATED_TO -> operation: `date-2020-07-activity-netwalker-ransomware-stole-data-after-targeting-lorien-health-7b5413f7716a`
- RELATED_TO -> operation: `date-2020-09-activity-netwalker-ransomware-hits-pakistan-s-largest-private-power-ut-1e945f776ed6`
- RELATED_TO -> operation: `date-2020-09-activity-netwalker-ransomware-hits-argentinian-government-demands-4-mi-ecbb9f6f3a08`
- RELATED_TO -> operation: `date-2020-09-activity-cyber-threat-startup-cygilant-hit-by-ransomware-nhttps-techcr-c4b3e3ba0ced`
- RELATED_TO -> operation: `date-2020-09-activity-equinix-data-center-giant-hit-by-netwalker-ransomware-4-5m-ra-9f63129236a5`
- RELATED_TO -> operation: `date-2020-10-activity-enel-group-hit-by-ransomware-again-netwalker-demands-14-milli-49d26e604ee0`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `unknown`

