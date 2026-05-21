# Viking Spider

## Aliases
- None

## Description
(Analyst1) Viking Spider first began ransom operations in December 2019, and they use ransomware known as Ragnar Locker to compromise and extort organizations. Below are key findings identified while researching Viking Spider activity.

• Viking Spider is the first ransomware attacker to install their own virtual machine (VM) into victim environments. They use this VM to evade detection, and they also use it as a launch point to execute the attack.
<br >• The gang is the first to use Facebook ads to pressure victims into paying the ransom.

• Viking Spider outsources call centers in India to contact victims asking them to pay the ransom or risk data exposure.

• Viking Spider uses Managed Service Provider (MSP) software to deliver malware and hacktools as well as provide remote access into victim environments.

• Viking Spider is one of the few gangs who conduct DDoS attacks alongside ransom attacks to pressure victims to pay. Another Cartel gang first used this tactic, but Viking Spider quickly adopted it for their uses as well.

• Viking Spider uses social media such as Twitter to shame non-paying victims publicly.

## Motivation
- Financial gain

## Known Tools
- [RagnarLocker](../tools/ragnarlocker.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[RagnarLocker](../tools/ragnarlocker.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [FIN8](../actors/fin8.md)
  - [UNC2447](../actors/unc2447.md)

## Related Groups
- None

## Operations
- {'date': '2020-04', 'activity': 'RagnarLocker ransomware hits EDP energy giant, asks for €10M\nhttps://www.bleepingcomputer.com/news/security/ragnarlocker-ransomware-hits-edp-energy-giant-asks-for-10m/'}
- {'date': '2020-05', 'activity': 'Ransomware deploys virtual machines to hide itself from antivirus software\nhttps://www.zdnet.com/article/ransomware-deploys-virtual-machines-to-hide-itself-from-antivirus-software/'}
- {'date': '2020-07', 'activity': 'Ragnar Locker Targets CWT in Ransomware Attack\nhttps://cybelangel.com/blog/ragnar-locker-targets-cwt/'}
- {'date': '2020-11', 'activity': 'Capcom hit by Ragnar Locker ransomware, 1TB allegedly stolen\nhttps://www.bleepingcomputer.com/news/security/capcom-hit-by-ragnar-locker-ransomware-1tb-allegedly-stolen/'}
- {'date': '2020-11', 'activity': 'Ransomware Group Turns to Facebook Ads\nhttps://krebsonsecurity.com/2020/11/ransomware-group-turns-to-facebook-ads/'}
- {'date': '2020-11', 'activity': 'Campari hit by Ragnar Locker Ransomware, $15 million demanded\nhttps://www.bleepingcomputer.com/news/security/campari-hit-by-ragnar-locker-ransomware-15-million-demanded/'}
- {'date': '2021-01', 'activity': 'Ragnar Locker Ransomware Attack Impacts Employee Records at Dassault Falcon Jet\nhttps://chaslescorp.com/ragnar-locker-ransomware-attack-impacts-employee-records-at-dassault-falcon-jet/'}
- {'date': '2021-06', 'activity': 'Computer memory maker ADATA hit by Ragnar Locker ransomware\nhttps://www.bleepingcomputer.com/news/security/computer-memory-maker-adata-hit-by-ragnar-locker-ransomware/'}
- {'date': '2021-09', 'activity': 'Ransomware gang threatens to leak data if victim contacts FBI, police\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-threatens-to-leak-data-if-victim-contacts-fbi-police/'}
- {'date': '2021-09', 'activity': 'Customer Care Giant TTEC Hit By Ransomware\nhttps://krebsonsecurity.com/2021/09/customer-care-giant-ttec-hit-by-ransomware/'}
- {'date': '2022-08', 'activity': 'Ragnar Locker Likely Behind Attack on Greek Gas Operator\nhttps://www.bankinfosecurity.com/ragnar-locker-likely-behind-attack-on-greek-gas-operator-a-19907'}
- {'date': '2022-09', 'activity': "Ragnar Locker ransomware claims attack on Portugal's flag airline\nhttps://www.bleepingcomputer.com/news/security/ragnar-locker-ransomware-claims-attack-on-portugals-flag-airline/"}
- {'date': '2022-11', 'activity': 'Ransomware gang targets Belgian municipality, hits police instead\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-targets-belgian-municipality-hits-police-instead/'}
- {'date': '2023-08', 'activity': 'Hackers claim to publish prominent Israeli hospital’s patient data\nhttps://therecord.media/israel-hospital-data-leaked-ragnar-locker-ransomware'}

## Countries
- [Unknown]

## Sectors
- Automotive
- Construction
- Energy
- Hospitality
- IT
- Law enforcement
- Media
- Telecommunications

## References
- https://analyst1.com/file-assets/RANSOM-MAFIA-ANALYSIS-OF-THE-WORLD%E2%80%99S-FIRST-RANSOMWARE-CARTEL.pdf
- https://cybernews.com/security/how-we-applied-to-work-with-ransomware-gang/

## Graph Relationships
- USES -> tool: `ragnarlocker`
- RELATED_TO -> operation: `date-2020-04-activity-ragnarlocker-ransomware-hits-edp-energy-giant-asks-for-10m-nh-582b78ce77a2`
- RELATED_TO -> operation: `date-2020-05-activity-ransomware-deploys-virtual-machines-to-hide-itself-from-antiv-25bf9abbb438`
- RELATED_TO -> operation: `date-2020-07-activity-ragnar-locker-targets-cwt-in-ransomware-attack-nhttps-cybelan-f8d24c1ad1b8`
- RELATED_TO -> operation: `date-2020-11-activity-capcom-hit-by-ragnar-locker-ransomware-1tb-allegedly-stolen-n-26188e5d44c7`
- RELATED_TO -> operation: `date-2020-11-activity-ransomware-group-turns-to-facebook-ads-nhttps-krebsonsecurity-f7a6f52d30aa`
- RELATED_TO -> operation: `date-2020-11-activity-campari-hit-by-ragnar-locker-ransomware-15-million-demanded-n-29d580fef1fb`
- RELATED_TO -> operation: `date-2021-01-activity-ragnar-locker-ransomware-attack-impacts-employee-records-at-d-365a73cb633f`
- RELATED_TO -> operation: `date-2021-06-activity-computer-memory-maker-adata-hit-by-ragnar-locker-ransomware-n-a941530bbe0e`
- RELATED_TO -> operation: `date-2021-09-activity-ransomware-gang-threatens-to-leak-data-if-victim-contacts-fbi-5d1a6a095b07`
- RELATED_TO -> operation: `date-2021-09-activity-customer-care-giant-ttec-hit-by-ransomware-nhttps-krebsonsecu-57f2281befb7`
- RELATED_TO -> operation: `date-2022-08-activity-ragnar-locker-likely-behind-attack-on-greek-gas-operator-nhtt-abea5487a1f6`
- RELATED_TO -> operation: `date-2022-09-activity-ragnar-locker-ransomware-claims-attack-on-portugal-s-flag-air-ce859f7d8fb1`
- RELATED_TO -> operation: `date-2022-11-activity-ransomware-gang-targets-belgian-municipality-hits-police-inst-ccce8c38fcd1`
- RELATED_TO -> operation: `date-2023-08-activity-hackers-claim-to-publish-prominent-israeli-hospital-s-patient-34d2f5e45b2a`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `it`
- TARGETS -> sector: `law-enforcement`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

