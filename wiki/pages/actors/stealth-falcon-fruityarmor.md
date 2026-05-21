# Stealth Falcon, FruityArmor

## Aliases
- Stealth Falcon
- FruityArmor
- Project Raven
- G0038

## Description
(Citizen Lab) This report describes a campaign of targeted spyware attacks carried out by a sophisticated operator, which we call Stealth Falcon. The attacks have been conducted from 2012 until the present, against Emirati journalists, activists, and dissidents. We discovered this campaign when an individual purporting to be from an apparently fictitious organization called “The Right to Fight” contacted Rori Donaghy. Donaghy, a UK-based journalist and founder of the Emirates Center for Human Rights, received a spyware-laden email in November 2015, purporting to offer him a position on a human rights panel. Donaghy has written critically of the United Arab Emirates (UAE) government in the past, and had recently published a series of articles based on leaked emails involving members of the UAE government.

Circumstantial evidence suggests a link between Stealth Falcon and the UAE government. We traced digital artifacts used in this campaign to links sent from an activist’s Twitter account in December 2012, a period when it appears to have been under government control. We also identified other bait content employed by this threat actor. We found 31 public tweets sent by Stealth Falcon, 30 of which were directly targeted at one of 27 victims. Of the 27 targets, 24 were obviously linked to the UAE, based on their profile information (e.g., photos, “UAE” in account name, location), and at least six targets appeared to be operated by people who were arrested, sought for arrest, or convicted in absentia by the UAE government, in relation to their Twitter activity.

## Motivation
- Information theft and espionage

## Known Tools
- [0-day-exploits](../tools/0-day-exploits.md) (used by 1 threat actors)
- [Deadglyph](../tools/deadglyph.md) (used by 1 threat actors)
- [StealthFalcon](../tools/stealthfalcon.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[0-day-exploits](../tools/0-day-exploits.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Deadglyph](../tools/deadglyph.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StealthFalcon](../tools/stealthfalcon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014', 'activity': 'Ex-NSA operatives reveal how they helped spy on targets for the Arab monarchy — dissidents, rival leaders and journalists.\nhttps://www.reuters.com/investigates/special-report/usa-spying-raven/'}
- {'date': '2016-10', 'activity': 'Windows zero-day exploit used in targeted attacks by FruityArmor APT\nhttps://securelist.com/windows-zero-day-exploit-used-in-targeted-attacks-by-fruityarmor-apt/76396/'}
- {'date': '2018-10', 'activity': 'Zero-day exploit (CVE-2018-8453) used in targeted attacks\nhttps://securelist.com/cve-2018-8453-used-in-targeted-attacks/88151/'}
- {'date': '2018-10', 'activity': 'Zero-day in Windows Kernel Transaction Manager (CVE-2018-8611)\nhttps://securelist.com/zero-day-in-windows-kernel-transaction-manager-cve-2018-8611/89253/'}
- {'date': '2019-09', 'activity': 'ESET researchers discovered a backdoor linked to malware used by the Stealth Falcon group, an operator of targeted spyware attacks against journalists, activists and dissidents in the Middle East.\nhttps://www.welivesecurity.com/2019/09/09/backdoor-stealth-falcon-group/'}
- {'date': '2023', 'activity': 'Stealth Falcon preying over Middle Eastern skies with Deadglyph\nhttps://www.welivesecurity.com/en/eset-research/stealth-falcon-preying-middle-eastern-skies-deadglyph/'}
- {'date': '2025-03', 'activity': 'Inside Stealth Falcon’s Espionage Campaign Using a Microsoft Zero-Day\nhttps://blog.checkpoint.com/research/inside-stealth-falcons-espionage-campaign-using-a-microsoft-zero-day/'}

## Countries
- UAE

## Sectors
- Civil society groups and Emirati journalists, activists and dissidents

## References
- https://citizenlab.ca/2016/05/stealth-falcon/

## Graph Relationships
- USES -> tool: `deadglyph`
- USES -> tool: `stealthfalcon`
- USES -> tool: `0-day-exploits`
- RELATED_TO -> operation: `date-2014-activity-ex-nsa-operatives-reveal-how-they-helped-spy-on-targets-for-the-91152fec4e5e`
- RELATED_TO -> operation: `date-2016-10-activity-windows-zero-day-exploit-used-in-targeted-attacks-by-fruityar-06d41d21f9de`
- RELATED_TO -> operation: `date-2018-10-activity-zero-day-exploit-cve-2018-8453-used-in-targeted-attacks-nhttp-31adadc06df2`
- RELATED_TO -> operation: `date-2018-10-activity-zero-day-in-windows-kernel-transaction-manager-cve-2018-8611-77db72d3eed1`
- RELATED_TO -> operation: `date-2019-09-activity-eset-researchers-discovered-a-backdoor-linked-to-malware-used-fcbe1ddc61aa`
- RELATED_TO -> operation: `date-2023-activity-stealth-falcon-preying-over-middle-eastern-skies-with-deadglyph-45218ffade3c`
- RELATED_TO -> operation: `date-2025-03-activity-inside-stealth-falcon-s-espionage-campaign-using-a-microsoft-d69bb1dbed47`
- TARGETS -> sector: `civil-society-groups-and-emirati-journalists-activists-and-dissidents`
- OPERATES_IN -> country: `uae`

