# FIN8

## Aliases
- ATK 113
- Syssphinx
- Storm-0288
- G0061

## Description
(FireEye) We attribute the use of this EoP to a financially motivated threat actor. In the past year, not only have we observed this group using similar infrastructure and tactics, techniques, and procedures (TTPs), but they are also the only group we have observed to date who uses the downloader PUNCHBUGGY and POS malware PUNCHTRACK. Designed to scrape both Track 1 and Track 2 payment card data, PUNCHTRACK is loaded and executed by a highly obfuscated launcher and is never saved to disk.

This actor has conducted operations on a large scale and at a rapid pace, displaying a level of operational awareness and ability to adapt their operations on the fly. These abilities, combined with targeted usage of an EoP exploit and the reconnaissance required to individually tailor phishing emails to victims, potentially speaks to the threat actors’ operational maturity and sophistication.

FireEye identified more than 100 organizations in North America that fell victim to this campaign.

## Motivation
- Financial crime

## Known Tools
- [RagnarLocker](../tools/ragnarlocker.md) (used by 3 threat actors)
- [BlackCat](../tools/blackcat.md) (used by 2 threat actors)
- [Sardonic](../tools/sardonic.md) (used by 2 threat actors)
- [BadHatch](../tools/badhatch.md) (used by 1 threat actors)
- [PoSlurp](../tools/poslurp.md) (used by 1 threat actors)
- [PunchBuggy](../tools/punchbuggy.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[RagnarLocker](../tools/ragnarlocker.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [UNC2447](../actors/unc2447.md)
  - [Viking Spider](../actors/viking-spider.md)
- **[BlackCat](../tools/blackcat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
- **[Sardonic](../tools/sardonic.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN7](../actors/fin7.md)
- **[BadHatch](../tools/badhatch.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PoSlurp](../tools/poslurp.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PunchBuggy](../tools/punchbuggy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016-03', 'activity': 'Tailored spear-phishing campaigns\nIn March 2016, a financially motivated threat actor launched several tailored spear phishing campaigns primarily targeting the retail, restaurant, and hospitality industries. The emails contained variations of Microsoft Word documents with embedded macros that, when enabled, downloaded and executed a malicious downloader that we refer to as PUNCHBUGGY.\nhttps://www.fireeye.com/blog/threat-research/2016/05/windows-zero-day-payment-cards.html'}
- {'date': '2017', 'activity': 'In early 2017, FIN8 began using environment variables paired with PowerShell’s ability to receive commands via stdin (standard input) to evade detection based on process command line arguments. In the February 2017 phishing document “COMPLAINT Homer Glynn.doc”\nhttps://www.fireeye.com/blog/threat-research/2017/06/obfuscation-in-the-wild.html'}
- {'date': '2019-03', 'activity': 'During the period of March to May 2019, Morphisec Labs observed a new, highly sophisticated variant of the ShellTea / PunchBuggy backdoor malware that attempted to infiltrate a number of machines within the network of a customer in the hotel-entertainment industry. It is believed that the malware was deployed as a result of several phishing attempts.\nhttp://blog.morphisec.com/security-alert-fin8-is-back'}
- {'date': '2019-07', 'activity': 'This blog will introduce a new reverse shell from FIN8, dubbed BADHATCH and compare publicly reported versions of ShellTea and PoSlurp to variants observed by Gigamon Applied Threat Research (ATR).\nhttps://atr-blog.gigamon.com/2019/07/23/abadbabe-8badf00d:-discovering-badhatch-and-a-detailed-look-at-fin8’s-tooling/'}
- {'date': '2021-03', 'activity': 'Fin8 Group is Back in Business with Improved BADHATCH Kit\nhttps://labs.bitdefender.com/2021/03/fin8-group-is-back-in-business-with-improved-badhatch-kit/'}
- {'date': '2021-07', 'activity': "FIN8 Threat Actor Spotted Once Again with New 'Sardonic' Backdoor\nhttps://www.bitdefender.com/blog/labs/fin8-threat-actor-spotted-once-again-with-new-sardonic-backdoor/"}
- {'date': '2022-12', 'activity': 'FIN8 Uses Revamped Sardonic Backdoor to Deliver Noberus Ransomware\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/syssphinx-fin8-backdoor'}

## Countries
- [Unknown]

## Sectors
- Entertainment
- Financial
- Food and Agriculture
- Healthcare
- Hospitality
- Retail

## References
- None

## Graph Relationships
- USES -> tool: `badhatch`
- USES -> tool: `blackcat`
- USES -> tool: `poslurp`
- USES -> tool: `punchbuggy`
- USES -> tool: `ragnarlocker`
- USES -> tool: `sardonic`
- RELATED_TO -> operation: `date-2016-03-activity-tailored-spear-phishing-campaigns-nin-march-2016-a-financiall-9cf4525bce3b`
- RELATED_TO -> operation: `date-2017-activity-in-early-2017-fin8-began-using-environment-variables-paired-with-7bd1d98d4991`
- RELATED_TO -> operation: `date-2019-03-activity-during-the-period-of-march-to-may-2019-morphisec-labs-observe-22981df052c5`
- RELATED_TO -> operation: `date-2019-07-activity-this-blog-will-introduce-a-new-reverse-shell-from-fin8-dubbed-c8101f5643c1`
- RELATED_TO -> operation: `date-2021-03-activity-fin8-group-is-back-in-business-with-improved-badhatch-kit-nht-1b08a1be768e`
- RELATED_TO -> operation: `date-2021-07-activity-fin8-threat-actor-spotted-once-again-with-new-sardonic-backdo-80e52714c6bd`
- RELATED_TO -> operation: `date-2022-12-activity-fin8-uses-revamped-sardonic-backdoor-to-deliver-noberus-ranso-10fe3a29b756`
- TARGETS -> sector: `entertainment`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `unknown`

