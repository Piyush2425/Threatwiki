# FIN11

## Aliases
- DEV-0950
- Lace Tempest
- Chubby Scorpius

## Description
(FireEye) Mandiant has also responded to numerous FIN11 intrusions, but we’ve only observed the group successfully monetize access in few instances. This could suggest that the actors cast a wide net during their phishing operations, then choose which victims to further exploit based on characteristics such as sector, geolocation or perceived security posture. Recently, FIN11 has deployed CLOP ransomware and threatened to publish exfiltrated data to pressure victims into paying ransom demands. The group’s shifting monetization methods—from point-of-sale (POS) malware in 2018, to ransomware in 2019, and hybrid extortion in 2020—is part of a larger trend in which criminal actors have increasingly focused on post-compromise ransomware deployment and data theft extortion.

Notably, FIN11 includes a subset of the activity security researchers call {{TA505, Graceful Spider, Gold Evergreen}}, but we do not attribute TA505’s early operations to FIN11 and caution against using the names interchangeably. Attribution of both historic TA505 activity and more recent FIN11 activity is complicated by the actors’ use of criminal service providers. Like most financially motivated actors, FIN11 doesn’t operate in a vacuum. We believe that the group has used services that provide anonymous domain registration, bulletproof hosting, code signing certificates, and private or semi-private malware. Outsourcing work to these criminal service providers likely enables FIN11 to increase the scale and sophistication of their operations.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Meterpreter](../tools/meterpreter.md) (used by 10 threat actors)
- [FlawedAmmyy](../tools/flawedammyy.md) (used by 6 threat actors)
- [AZORult](../tools/azorult.md) (used by 4 threat actors)
- [TinyMet](../tools/tinymet.md) (used by 4 threat actors)
- [VIDAR](../tools/vidar.md) (used by 3 threat actors)
- [Amadey](../tools/amadey.md) (used by 2 threat actors)
- [AndroMut](../tools/andromut.md) (used by 2 threat actors)
- [Clop](../tools/clop.md) (used by 2 threat actors)
- [Get2](../tools/get2.md) (used by 2 threat actors)
- [MINEBRIDGE](../tools/minebridge.md) (used by 2 threat actors)
- [SCRAPMINT](../tools/scrapmint.md) (used by 2 threat actors)
- [BLUESTEAL](../tools/bluesteal.md) (used by 1 threat actors)
- [EMASTEAL](../tools/emasteal.md) (used by 1 threat actors)
- [FLOWERPIPE](../tools/flowerpipe.md) (used by 1 threat actors)
- [FORKBEARD](../tools/forkbeard.md) (used by 1 threat actors)
- [JESTBOT](../tools/jestbot.md) (used by 1 threat actors)
- [MINEDOOR](../tools/minedoor.md) (used by 1 threat actors)
- [MIXLABEL](../tools/mixlabel.md) (used by 1 threat actors)
- [NAILGUN](../tools/nailgun.md) (used by 1 threat actors)
- [POPFLASH](../tools/popflash.md) (used by 1 threat actors)
- [SALTLICK](../tools/saltlick.md) (used by 1 threat actors)
- [SHORTBENCH](../tools/shortbench.md) (used by 1 threat actors)
- [SLOWROLL](../tools/slowroll.md) (used by 1 threat actors)
- [SPOONBEARD](../tools/spoonbeard.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Meterpreter](../tools/meterpreter.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [FIN7](../actors/fin7.md)
  - [GCMAN](../actors/gcman.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [Tomiris](../actors/tomiris.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[FlawedAmmyy](../tools/flawedammyy.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Buhtrap, Ratopak Spider](../actors/buhtrap-ratopak-spider.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Cobalt Group](../actors/cobalt-group.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[AZORult](../tools/azorult.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [TA516](../actors/ta516.md)
  - [TA558](../actors/ta558.md)
- **[TinyMet](../tools/tinymet.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[VIDAR](../tools/vidar.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Pinchy Spider, Gold Southfield](../actors/pinchy-spider-gold-southfield.md)
  - [Scattered Spider](../actors/scattered-spider.md)
- **[Amadey](../tools/amadey.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[AndroMut](../tools/andromut.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[Clop](../tools/clop.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
- **[Get2](../tools/get2.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[MINEBRIDGE](../tools/minebridge.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[SCRAPMINT](../tools/scrapmint.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[BLUESTEAL](../tools/bluesteal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EMASTEAL](../tools/emasteal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FLOWERPIPE](../tools/flowerpipe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FORKBEARD](../tools/forkbeard.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[JESTBOT](../tools/jestbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MINEDOOR](../tools/minedoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MIXLABEL](../tools/mixlabel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NAILGUN](../tools/nailgun.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[POPFLASH](../tools/popflash.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- +4 more tools

## Related Groups
- None

## Operations
- {'date': '2019-12', 'activity': 'Ransomware attack on Maastricht University\nhttps://www.bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack/'}
- {'date': '2020-03', 'activity': 'U.S. pharmaceutical giant ExecuPharm has become the latest victim of data-stealing ransomware.\nExecuPharm said in a letter to the Vermont attorney general’s office that it was hit by a ransomware attack on March 13, and warned that Social Security numbers, financial information, driver licenses, passport numbers and other sensitive data may have been accessed.\nBut TechCrunch has now learned that the ransomware group behind the attack has published the data stolen from the company’s servers.\nhttps://techcrunch.com/2020/04/27/execupharm-clop-ransomware/'}
- {'date': '2020-10', 'activity': 'Software AG IT giant hit with $23 million ransom by Clop ransomware\nhttps://www.bleepingcomputer.com/news/security/software-ag-it-giant-hit-with-23-million-ransom-by-clop-ransomware/'}
- {'date': '2020-12', 'activity': 'Global Accellion data breaches linked to Clop ransomware gang\nhttps://www.bleepingcomputer.com/news/security/global-accellion-data-breaches-linked-to-clop-ransomware-gang/'}
- {'date': '2020-12', 'activity': 'Singtel, QIMR Berghofer report Accellion-related data breaches\nhttps://www.bleepingcomputer.com/news/security/singtel-qimr-berghofer-report-accellion-related-data-breaches/'}
- {'date': '2020-12', 'activity': 'New Zealand Reserve Bank breached using bug patched on Xmas Eve\nhttps://www.bleepingcomputer.com/news/security/new-zealand-reserve-bank-breached-using-bug-patched-on-xmas-eve/'}
- {'date': '2021-01', 'activity': 'Australian securities regulator discloses security breach\nhttps://www.bleepingcomputer.com/news/security/australian-securities-regulator-discloses-security-breach/'}
- {'date': '2021-01', 'activity': 'Data breach exposes 1.6 million Washington unemployment claims\nhttps://www.bleepingcomputer.com/news/security/data-breach-exposes-16-million-washington-unemployment-claims/'}
- {'date': '2021-02', 'activity': 'Hacker Claims to Have Stolen Files Belonging to Prominent Law Firm Jones Day\nhttps://www.wsj.com/articles/hacker-claims-to-have-stolen-files-belonging-to-prominent-law-firm-jones-day-11613514532'}
- {'date': '2021-02', 'activity': 'Clop ransomware gang leaks online what looks like stolen Bombardier blueprints of GlobalEye radar snoop jet\nhttps://www.theregister.com/2021/02/23/bombardier_clop_ransomware_leaks/'}
- {'date': '2021-02', 'activity': 'Kroger data breach exposes pharmacy and employee data\nhttps://www.bleepingcomputer.com/news/security/kroger-data-breach-exposes-pharmacy-and-employee-data/'}
- {'date': '2021-03', 'activity': 'Cybersecurity firm Qualys is the latest victim of Accellion hacks\nhttps://www.bleepingcomputer.com/news/security/cybersecurity-firm-qualys-is-the-latest-victim-of-accellion-hacks/'}
- {'date': '2021-03', 'activity': 'Ransomware gang leaks data stolen from Colorado, Miami universities\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-leaks-data-stolen-from-colorado-miami-universities/'}
- {'date': '2021-03', 'activity': 'Energy giant Shell discloses data breach after Accellion hack\nhttps://www.bleepingcomputer.com/news/security/energy-giant-shell-discloses-data-breach-after-accellion-hack/'}
- {'date': '2021-03', 'activity': 'Ransomware gang urges victims’ customers to demand a ransom payment\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-urges-victims-customers-to-demand-a-ransom-payment/'}
- {'date': '2021-03', 'activity': 'Ransomware group targets universities in Maryland, California in new data leaks\nhttps://www.zdnet.com/article/ransomware-group-targets-universities-of-maryland-california-in-new-data-leaks/'}
- {'date': '2021-03', 'activity': 'Ransomware gang leaks data from Stanford, Maryland universities\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-leaks-data-from-stanford-maryland-universities/'}
- {'date': '2021-04', 'activity': 'More Accellion Health Data Breaches Revealed\nhttps://www.healthcareinfosecurity.com/more-accellion-health-data-breaches-revealed-a-16350'}
- {'date': '2021-06', 'activity': 'Clop ransomware is back in business after recent arrests\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-is-back-in-business-after-recent-arrests/'}
- {'date': '2021-10', 'activity': 'Clop ransomware gang is leaking confidential data from the UK police\nhttps://securityaffairs.co/wordpress/125792/cyber-crime/clop-ransomware-uk-police.html'}
- {'date': '2021-11', 'activity': 'Marine services provider Swire Pacific Offshore hit by ransomware\nhttps://www.bleepingcomputer.com/news/security/marine-services-provider-swire-pacific-offshore-hit-by-ransomware/'}
- {'date': '2022-04', 'activity': 'Clop ransomware gang is back, hits 21 victims in a single month\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-gang-is-back-hits-21-victims-in-a-single-month/'}
- {'date': '2022-08', 'activity': 'Hackers attack UK water supplier but extort wrong company\nhttps://www.bleepingcomputer.com/news/security/hackers-attack-uk-water-supplier-but-extort-wrong-company/\nhttps://therecord.media/ransomware-group-may-have-stolen-customer-bank-details-from-british-water-company/'}
- {'date': '2022-09', 'activity': 'FIN11 is Back : Impersonates Popular Video Conference Application\nhttps://www.cyfirma.com/outofband/fin11-is-back-impersonates-popular-video-conference-application/'}
- {'date': '2022-12', 'activity': 'Cl0p Ransomware Targets Linux Systems with Flawed Encryption\nhttps://www.sentinelone.com/labs/cl0p-ransomware-targets-linux-systems-with-flawed-encryption-decryptor-available/'}
- {'date': '2023-02', 'activity': 'Clop ransomware claims it breached 130 orgs using GoAnywhere zero-day\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-claims-it-breached-130-orgs-using-goanywhere-zero-day/'}
- {'date': '2023-03', 'activity': 'Clop ransomware gang begins extorting GoAnywhere zero-day victims\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-gang-begins-extorting-goanywhere-zero-day-victims/'}
- {'date': '2023-03', 'activity': 'Clop ransomware claims Saks Fifth Avenue, retailer says mock data stolen\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-claims-saks-fifth-avenue-retailer-says-mock-data-stolen/'}
- {'date': '2023-03', 'activity': 'City of Toronto confirms data theft, Clop claims responsibility\nhttps://www.bleepingcomputer.com/news/security/city-of-toronto-confirms-data-theft-clop-claims-responsibility/'}
- {'date': '2023-03', 'activity': 'Procter & Gamble confirms data theft via GoAnywhere zero-day\nhttps://www.bleepingcomputer.com/news/security/procter-and-gamble-confirms-data-theft-via-goanywhere-zero-day/'}
- {'date': '2023-03', 'activity': 'UK Pension Protection Fund latest victim of GoAnywhere hack\nhttps://therecord.media/uk-pension-protection-fund-clop-goanywhere-fortra'}
- {'date': '2023-03', 'activity': 'Crown Resorts confirms ransom demand after GoAnywhere breach\nhttps://www.bleepingcomputer.com/news/security/crown-resorts-confirms-ransom-demand-after-goanywhere-breach/'}
- {'date': '2023-03', 'activity': 'Tasmania officials: 16,000 student documents leaked by Clop ransomware group\nhttps://therecord.media/tasmania-government-ransomware-clop-student-documents'}
- {'date': '2023-04', 'activity': 'Microsoft: Clop and LockBit ransomware behind PaperCut server hacks\nhttps://www.bleepingcomputer.com/news/security/microsoft-clop-and-lockbit-ransomware-behind-papercut-server-hacks/'}
- {'date': '2023-05', 'activity': 'Microsoft links Clop ransomware gang to MOVEit data-theft attacks\nhttps://www.bleepingcomputer.com/news/security/microsoft-links-clop-ransomware-gang-to-moveit-data-theft-attacks/\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-gang-starts-extorting-moveit-data-theft-victims/'}
- {'date': '2023-05', 'activity': 'Missouri warns that health info was stolen in IBM MOVEit data breach\nhttps://www.bleepingcomputer.com/news/security/missouri-warns-that-health-info-was-stolen-in-ibm-moveit-data-breach/'}
- {'date': '2023-05', 'activity': 'US govt contractor Serco discloses data breach after MoveIT attacks\nhttps://www.bleepingcomputer.com/news/security/us-govt-contractor-serco-discloses-data-breach-after-moveit-attacks/'}
- {'date': '2023-05', 'activity': 'Colorado warns 4 million of data stolen in IBM MOVEit breach\nhttps://www.bleepingcomputer.com/news/security/colorado-warns-4-million-of-data-stolen-in-ibm-moveit-breach/'}
- {'date': '2023-05', 'activity': 'Russian cyber thieves linked to personal data breach at North Carolina hospitals\nhttps://news.yahoo.com/russian-cyber-thieves-linked-personal-202630737.html'}
- {'date': '2023-05', 'activity': 'Sony confirms data breach impacting thousands in the U.S.\nhttps://www.bleepingcomputer.com/news/security/sony-confirms-data-breach-impacting-thousands-in-the-us/'}
- {'date': '2023-05', 'activity': 'Third Flagstar Bank data breach since 2021 affects 800,000 customers\nhttps://www.bleepingcomputer.com/news/security/third-flagstar-bank-data-breach-since-2021-affects-800-000-customers/'}
- {'date': '2023-05', 'activity': 'Maine govt notifies 1.3 million people of MOVEit data breach\nhttps://www.bleepingcomputer.com/news/security/maine-govt-notifies-13-million-people-of-moveit-data-breach/'}
- {'date': '2023-05', 'activity': 'Amazon confirms employee data breach after vendor hack\nhttps://www.bleepingcomputer.com/news/security/amazon-confirms-employee-data-breach-after-vendor-hack/'}
- {'date': '2023-05', 'activity': 'Auto parts giant AutoZone warns of MOVEit data breach\nhttps://www.bleepingcomputer.com/news/security/auto-parts-giant-autozone-warns-of-moveit-data-breach/'}
- {'date': '2023-06', 'activity': 'Delta Dental of California data breach exposed info of 7 million people\nhttps://www.bleepingcomputer.com/news/security/delta-dental-of-california-data-breach-exposed-info-of-7-million-people/'}
- {'date': '2023-06', 'activity': 'MOVEIt breach impacts GenWorth, CalPERS as data for 3.2 million exposed\nhttps://www.bleepingcomputer.com/news/security/moveit-breach-impacts-genworth-calpers-as-data-for-32-million-exposed/'}
- {'date': '2023-06', 'activity': 'Hackers steal data of 45,000 New York City students in MOVEit breach\nhttps://www.bleepingcomputer.com/news/security/hackers-steal-data-of-45-000-new-york-city-students-in-moveit-breach/'}
- {'date': '2023-06', 'activity': 'Siemens Energy confirms data breach after MOVEit data-theft attack\nhttps://www.bleepingcomputer.com/news/security/siemens-energy-confirms-data-breach-after-moveit-data-theft-attack/'}
- {'date': '2023-07', 'activity': 'Shell Becomes Latest Cl0p MOVEit Victim\nhttps://www.darkreading.com/attacks-breaches/shell-latest-cl0p-moveit-victim'}
- {'date': '2023-07', 'activity': 'Radisson Hotels, major insurance firms become latest MOVEit victims to disclose breaches\nhttps://therecord.media/radisson-hotels-major-insurance-firms-disclose-moveit-incidents'}
- {'date': '2023-07', 'activity': 'Shutterfly says Clop ransomware attack did not impact customer data\nhttps://www.bleepingcomputer.com/news/security/shutterfly-says-clop-ransomware-attack-did-not-impact-customer-data/'}
- {'date': '2023-07', 'activity': 'BlackCat, Clop claim ransomware attack on cosmetics maker Estée Lauder\nhttps://therecord.media/blackcat-clop-claim-cyberattack-on-estee-lauder'}
- {'date': '2023-07', 'activity': 'Clop now leaks data stolen in MOVEit attacks on clearweb sites\nhttps://www.bleepingcomputer.com/news/security/clop-now-leaks-data-stolen-in-moveit-attacks-on-clearweb-sites/'}
- {'date': '2023-07', 'activity': 'Medical files of 8M-plus people fall into hands of Clop via MOVEit mega-bug\nhttps://www.theregister.com/2023/07/27/maximus_deloitte_moveit_hack/'}
- {'date': '2023-07', 'activity': 'Welltok data breach exposes data of 8.5 million US patients\nhttps://www.bleepingcomputer.com/news/security/welltok-data-breach-exposes-data-of-85-million-us-patients/'}
- {'date': '2023-08', 'activity': 'Clop ransomware now uses torrents to leak data and evade takedowns\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-now-uses-torrents-to-leak-data-and-evade-takedowns/'}
- {'date': '2023-09', 'activity': 'Johnson & Johnson discloses IBM data breach impacting patients\nhttps://www.bleepingcomputer.com/news/security/johnson-and-johnson-discloses-ibm-data-breach-impacting-patients/'}
- {'date': '2023-09', 'activity': 'CL0P Seeds ^_- Gotta Catch Em All!\nhttps://unit42.paloaltonetworks.com/cl0p-group-distributes-ransomware-data-with-torrents/'}
- {'date': '2023-11', 'activity': 'Microsoft: SysAid zero-day flaw exploited in Clop ransomware attacks\nhttps://www.bleepingcomputer.com/news/security/microsoft-sysaid-zero-day-flaw-exploited-in-clop-ransomware-attacks/'}
- {'date': '2024-02', 'activity': 'French unemployment agency data breach impacts 43 million people\nhttps://www.bleepingcomputer.com/news/security/french-unemployment-agency-data-breach-impacts-43-million-people/'}
- {'date': '2024-12', 'activity': 'Clop ransomware claims responsibility for Cleo data theft attacks\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-claims-responsibility-for-cleo-data-theft-attacks/'}
- {'date': '2024-12', 'activity': 'Clop ransomware is now extorting 66 Cleo data-theft victims\nhttps://www.bleepingcomputer.com/news/security/clop-ransomware-is-now-extorting-66-cleo-data-theft-victims/'}
- {'date': '2024-12', 'activity': 'Food giant WK Kellogg discloses data breach linked to Clop ransomware\nhttps://www.bleepingcomputer.com/news/security/food-giant-wk-kellogg-discloses-data-breach-linked-to-clop-ransomware/'}
- {'date': '2025-03', 'activity': 'Retail giant Sam’s Club investigates Clop ransomware breach claims\nhttps://www.bleepingcomputer.com/news/security/retail-giant-sams-club-investigates-clop-ransomware-breach-claims/'}

## Countries
- [Unknown]

## Sectors
- Defense
- Education
- Energy
- Financial
- Hospitality
- Retail
- Telecommunications
- Technology
- Transportation

## References
- https://www.fireeye.com/blog/threat-research/2020/10/fin11-email-campaigns-precursor-for-ransomware-data-theft.html
- https://cybernews.com/security/cl0p-hacker-hides-in-ukraine/
- https://therecord.media/clop-moveit-zero-day-dustin-childs-interview
- https://konbriefing.com/en-topics/cyber-attacks-moveit-victim-list.html

## Graph Relationships
- USES -> tool: `amadey`
- USES -> tool: `andromut`
- USES -> tool: `azorult`
- USES -> tool: `bluesteal`
- USES -> tool: `clop`
- USES -> tool: `emasteal`
- USES -> tool: `flawedammyy`
- USES -> tool: `flowerpipe`
- USES -> tool: `forkbeard`
- USES -> tool: `get2`
- USES -> tool: `jestbot`
- USES -> tool: `meterpreter`
- USES -> tool: `minebridge`
- USES -> tool: `minedoor`
- USES -> tool: `mixlabel`
- USES -> tool: `nailgun`
- USES -> tool: `popflash`
- USES -> tool: `saltlick`
- USES -> tool: `scrapmint`
- USES -> tool: `shortbench`
- USES -> tool: `slowroll`
- USES -> tool: `spoonbeard`
- USES -> tool: `tinymet`
- USES -> tool: `vidar`
- RELATED_TO -> operation: `date-2019-12-activity-ransomware-attack-on-maastricht-university-nhttps-www-bleepin-e86a76133963`
- RELATED_TO -> operation: `date-2020-03-activity-u-s-pharmaceutical-giant-execupharm-has-become-the-latest-vic-2f813a94f122`
- RELATED_TO -> operation: `date-2020-10-activity-software-ag-it-giant-hit-with-23-million-ransom-by-clop-ranso-ae1caba4d592`
- RELATED_TO -> operation: `date-2020-12-activity-global-accellion-data-breaches-linked-to-clop-ransomware-gang-8a8b8eb652c8`
- RELATED_TO -> operation: `date-2020-12-activity-singtel-qimr-berghofer-report-accellion-related-data-breaches-d82bb94a8291`
- RELATED_TO -> operation: `date-2020-12-activity-new-zealand-reserve-bank-breached-using-bug-patched-on-xmas-e-43f429cba338`
- RELATED_TO -> operation: `date-2021-01-activity-australian-securities-regulator-discloses-security-breach-nht-c229c0f5cec9`
- RELATED_TO -> operation: `date-2021-01-activity-data-breach-exposes-1-6-million-washington-unemployment-claim-34bb5681292a`
- RELATED_TO -> operation: `date-2021-02-activity-hacker-claims-to-have-stolen-files-belonging-to-prominent-law-5265f22a040a`
- RELATED_TO -> operation: `date-2021-02-activity-clop-ransomware-gang-leaks-online-what-looks-like-stolen-bomb-996d11adb50f`
- RELATED_TO -> operation: `date-2021-02-activity-kroger-data-breach-exposes-pharmacy-and-employee-data-nhttps-465eaa64897c`
- RELATED_TO -> operation: `date-2021-03-activity-cybersecurity-firm-qualys-is-the-latest-victim-of-accellion-h-139503e6a8a9`
- RELATED_TO -> operation: `date-2021-03-activity-ransomware-gang-leaks-data-stolen-from-colorado-miami-univers-c63f7c119617`
- RELATED_TO -> operation: `date-2021-03-activity-energy-giant-shell-discloses-data-breach-after-accellion-hack-79b8ce4690bd`
- RELATED_TO -> operation: `date-2021-03-activity-ransomware-gang-urges-victims-customers-to-demand-a-ransom-pa-094639d87537`
- RELATED_TO -> operation: `date-2021-03-activity-ransomware-group-targets-universities-in-maryland-california-155105318a65`
- RELATED_TO -> operation: `date-2021-03-activity-ransomware-gang-leaks-data-from-stanford-maryland-universitie-83f6f7eb08c5`
- RELATED_TO -> operation: `date-2021-04-activity-more-accellion-health-data-breaches-revealed-nhttps-www-healt-29724a64c5cb`
- RELATED_TO -> operation: `date-2021-06-activity-clop-ransomware-is-back-in-business-after-recent-arrests-nhtt-3573973cbc7e`
- RELATED_TO -> operation: `date-2021-10-activity-clop-ransomware-gang-is-leaking-confidential-data-from-the-uk-8ea9cb86c7a4`
- RELATED_TO -> operation: `date-2021-11-activity-marine-services-provider-swire-pacific-offshore-hit-by-ransom-ecdfa7a4b41b`
- RELATED_TO -> operation: `date-2022-04-activity-clop-ransomware-gang-is-back-hits-21-victims-in-a-single-mont-2dd2cecd22aa`
- RELATED_TO -> operation: `date-2022-08-activity-hackers-attack-uk-water-supplier-but-extort-wrong-company-nht-8e3c22435303`
- RELATED_TO -> operation: `date-2022-09-activity-fin11-is-back-impersonates-popular-video-conference-applicati-1a2cf5b00e61`
- RELATED_TO -> operation: `date-2022-12-activity-cl0p-ransomware-targets-linux-systems-with-flawed-encryption-27b77326d658`
- RELATED_TO -> operation: `date-2023-02-activity-clop-ransomware-claims-it-breached-130-orgs-using-goanywhere-12dcaba22ed9`
- RELATED_TO -> operation: `date-2023-03-activity-clop-ransomware-gang-begins-extorting-goanywhere-zero-day-vic-2e4d75b0bd5d`
- RELATED_TO -> operation: `date-2023-03-activity-clop-ransomware-claims-saks-fifth-avenue-retailer-says-mock-d-b2c29b742aa8`
- RELATED_TO -> operation: `date-2023-03-activity-city-of-toronto-confirms-data-theft-clop-claims-responsibilit-d82f766cc136`
- RELATED_TO -> operation: `date-2023-03-activity-procter-gamble-confirms-data-theft-via-goanywhere-zero-day-nh-4bdb85d92292`
- RELATED_TO -> operation: `date-2023-03-activity-uk-pension-protection-fund-latest-victim-of-goanywhere-hack-n-b6e321ec666a`
- RELATED_TO -> operation: `date-2023-03-activity-crown-resorts-confirms-ransom-demand-after-goanywhere-breach-77ad62599bd0`
- RELATED_TO -> operation: `date-2023-03-activity-tasmania-officials-16-000-student-documents-leaked-by-clop-ra-44b684b05fb0`
- RELATED_TO -> operation: `date-2023-04-activity-microsoft-clop-and-lockbit-ransomware-behind-papercut-server-6ce7474b64f3`
- RELATED_TO -> operation: `date-2023-05-activity-microsoft-links-clop-ransomware-gang-to-moveit-data-theft-att-e867142b9de5`
- RELATED_TO -> operation: `date-2023-05-activity-missouri-warns-that-health-info-was-stolen-in-ibm-moveit-data-77e5b7848194`
- RELATED_TO -> operation: `date-2023-05-activity-us-govt-contractor-serco-discloses-data-breach-after-moveit-a-ce52514e9e17`
- RELATED_TO -> operation: `date-2023-05-activity-colorado-warns-4-million-of-data-stolen-in-ibm-moveit-breach-cbd64f630abd`
- RELATED_TO -> operation: `date-2023-05-activity-russian-cyber-thieves-linked-to-personal-data-breach-at-north-c14914d1190e`
- RELATED_TO -> operation: `date-2023-05-activity-sony-confirms-data-breach-impacting-thousands-in-the-u-s-nhtt-296965e24217`
- RELATED_TO -> operation: `date-2023-05-activity-third-flagstar-bank-data-breach-since-2021-affects-800-000-cu-1274887b5c9a`
- RELATED_TO -> operation: `date-2023-05-activity-maine-govt-notifies-1-3-million-people-of-moveit-data-breach-b736cc9cebc4`
- RELATED_TO -> operation: `date-2023-05-activity-amazon-confirms-employee-data-breach-after-vendor-hack-nhttps-0d11740d3c85`
- RELATED_TO -> operation: `date-2023-05-activity-auto-parts-giant-autozone-warns-of-moveit-data-breach-nhttps-5e306ebbf74e`
- RELATED_TO -> operation: `date-2023-06-activity-delta-dental-of-california-data-breach-exposed-info-of-7-mill-dfef71a81281`
- RELATED_TO -> operation: `date-2023-06-activity-moveit-breach-impacts-genworth-calpers-as-data-for-3-2-millio-797ed6c6d9f3`
- RELATED_TO -> operation: `date-2023-06-activity-hackers-steal-data-of-45-000-new-york-city-students-in-moveit-3351eb748842`
- RELATED_TO -> operation: `date-2023-06-activity-siemens-energy-confirms-data-breach-after-moveit-data-theft-a-0a1ec4852ab7`
- RELATED_TO -> operation: `date-2023-07-activity-shell-becomes-latest-cl0p-moveit-victim-nhttps-www-darkreadin-ae2bb99965d9`
- RELATED_TO -> operation: `date-2023-07-activity-radisson-hotels-major-insurance-firms-become-latest-moveit-vi-fa655127f761`
- RELATED_TO -> operation: `date-2023-07-activity-shutterfly-says-clop-ransomware-attack-did-not-impact-custome-06b088adf474`
- RELATED_TO -> operation: `date-2023-07-activity-blackcat-clop-claim-ransomware-attack-on-cosmetics-maker-est-321d404bfe05`
- RELATED_TO -> operation: `date-2023-07-activity-clop-now-leaks-data-stolen-in-moveit-attacks-on-clearweb-site-1619cc6d7168`
- RELATED_TO -> operation: `date-2023-07-activity-medical-files-of-8m-plus-people-fall-into-hands-of-clop-via-m-956fea22e847`
- RELATED_TO -> operation: `date-2023-07-activity-welltok-data-breach-exposes-data-of-8-5-million-us-patients-n-d2948c3dbcb1`
- RELATED_TO -> operation: `date-2023-08-activity-clop-ransomware-now-uses-torrents-to-leak-data-and-evade-take-852353d4c54e`
- RELATED_TO -> operation: `date-2023-09-activity-johnson-johnson-discloses-ibm-data-breach-impacting-patients-6f13f193b294`
- RELATED_TO -> operation: `date-2023-09-activity-cl0p-seeds-gotta-catch-em-all-nhttps-unit42-paloaltonetworks-927354ed243b`
- RELATED_TO -> operation: `date-2023-11-activity-microsoft-sysaid-zero-day-flaw-exploited-in-clop-ransomware-a-a817277327b6`
- RELATED_TO -> operation: `date-2024-02-activity-french-unemployment-agency-data-breach-impacts-43-million-peo-aa4ddc09e957`
- RELATED_TO -> operation: `date-2024-12-activity-clop-ransomware-claims-responsibility-for-cleo-data-theft-att-a68fb178e5db`
- RELATED_TO -> operation: `date-2024-12-activity-clop-ransomware-is-now-extorting-66-cleo-data-theft-victims-n-a698e62ad861`
- RELATED_TO -> operation: `date-2024-12-activity-food-giant-wk-kellogg-discloses-data-breach-linked-to-clop-ra-633f2f461f63`
- RELATED_TO -> operation: `date-2025-03-activity-retail-giant-sam-s-club-investigates-clop-ransomware-breach-c-f3e03bde9266`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `unknown`

