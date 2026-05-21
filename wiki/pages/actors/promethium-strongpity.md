# Promethium, StrongPity

## Aliases
- Promethium
- StrongPity
- APT-C-41
- Magenta Dust
- G0056

## Description
Promethium is an activity group that has been active since at least 2012. The group conducted a campaign in May 2016 and has heavily targeted Turkish victims. Promethium has demonstrated similarity to another activity group called {{Neodymium}} due to overlapping victim and campaign characteristics.

(Microsoft) Promethium is an activity group that has been active as early as 2012. The group primarily uses Truvasys, a first-stage malware that has been in circulation for several years. Truvasys has been involved in several attack campaigns, where it has masqueraded as one of server common computer utilities, including WinUtils, TrueCrypt, WinRAR, or SanDisk. In each of the campaigns, Truvasys malware evolved with additional features—this shows a close relationship between the activity groups behind the campaigns and the developers of the malware.

## Motivation
- Information theft and espionage

## Known Tools
- [StrongPity](../tools/strongpity.md) (used by 1 threat actors)
- [StrongPity2](../tools/strongpity2.md) (used by 1 threat actors)
- [StrongPity3](../tools/strongpity3.md) (used by 1 threat actors)
- [Truvasys](../tools/truvasys.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[StrongPity](../tools/strongpity.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StrongPity2](../tools/strongpity2.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StrongPity3](../tools/strongpity3.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Truvasys](../tools/truvasys.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-03', 'activity': 'Sandvine’s PacketLogic Devices Used to Deploy Government Spyware in Turkey and Redirect Egyptian Users to Affiliate Ads?\nhttps://citizenlab.ca/2018/03/bad-traffic-sandvines-packetlogic-devices-deploy-government-spyware-turkey-syria/'}
- {'date': '2018-03', 'activity': 'Two months after the Citizen Lab report, Cylance found new Promethium/StrongPity activity, utilizing new infrastructure. The observed domains all appeared to have been registered about two weeks after Citizen Lab’s report.  The malware has continued to adapt as new information is published. Minimal effort and code changes were all that was required to stay out of the limelight. Cylance observed new domains, new IP addresses, filename changes, and small code obfuscation changes.\nhttps://threatvector.cylance.com/en_us/home/whack-a-mole-the-impact-of-threat-intelligence-on-adversaries.html'}
- {'date': '2019-07', 'activity': 'In early July 2019 Alien Labs began identifying new samples resembling StrongPity. The new malware samples have been unreported and generally appear to have been created and deployed to targets following a toolset rebuild in response to the above public reporting during the fourth quarter of 2018.\nhttps://www.alienvault.com/blogs/labs-research/newly-identified-strongpity-operations#When:13:00:00Z'}
- {'date': '2019', 'activity': 'PROMETHIUM extends global reach with StrongPity3 APT\nhttps://blog.talosintelligence.com/2020/06/promethium-extends-with-strongpity3.html'}
- {'date': '2020-02', 'activity': 'We recently detected a new, ongoing data exfiltration campaign targeting victims in Turkey that started in February 2020.\nhttps://securelist.com/apt-trends-report-q1-2020/96826/'}
- {'date': '2021-07', 'activity': 'StrongPity APT Group Deploys Android Malware for the First Time\nhttps://www.trendmicro.com/en_us/research/21/g/strongpity-apt-group-deploys-android-malware-for-the-first-time.html'}
- {'date': '2021-11', 'activity': 'A new StrongPity variant hides behind Notepad++ installation\nhttps://blog.minerva-labs.com/a-new-strongpity-variant-hides-behind-notepad-installation'}
- {'date': '2021-11', 'activity': 'StrongPity espionage campaign targeting Android users\nhttps://www.welivesecurity.com/2023/01/10/strongpity-espionage-campaign-targeting-android-users/'}

## Countries
- Turkey

## Sectors
- None

## References
- https://www.microsoft.com/security/blog/2016/12/14/twin-zero-day-attacks-promethium-and-neodymium-target-individuals-in-europe/
- https://securelist.com/on-the-strongpity-waterhole-attacks-targeting-italian-and-belgian-encryption-users/76147/
- https://www.bitdefender.com/files/News/CaseStudies/study/353/Bitdefender-Whitepaper-StrongPity-APT.pdf
- https://anchorednarratives.substack.com/p/recover-your-files-with-strongpity

## Graph Relationships
- USES -> tool: `strongpity`
- USES -> tool: `strongpity2`
- USES -> tool: `strongpity3`
- USES -> tool: `truvasys`
- RELATED_TO -> operation: `date-2018-03-activity-sandvine-s-packetlogic-devices-used-to-deploy-government-spyw-9d2b430c9bc5`
- RELATED_TO -> operation: `date-2018-03-activity-two-months-after-the-citizen-lab-report-cylance-found-new-pro-b79b58b7cc11`
- RELATED_TO -> operation: `date-2019-07-activity-in-early-july-2019-alien-labs-began-identifying-new-samples-r-8e92f7366dba`
- RELATED_TO -> operation: `date-2019-activity-promethium-extends-global-reach-with-strongpity3-apt-nhttps-blog-05c6748c0633`
- RELATED_TO -> operation: `date-2020-02-activity-we-recently-detected-a-new-ongoing-data-exfiltration-campaign-ef74b63fccde`
- RELATED_TO -> operation: `date-2021-07-activity-strongpity-apt-group-deploys-android-malware-for-the-first-ti-c05c3cfffe71`
- RELATED_TO -> operation: `date-2021-11-activity-a-new-strongpity-variant-hides-behind-notepad-installation-nh-dd5c43b49d7d`
- RELATED_TO -> operation: `date-2021-11-activity-strongpity-espionage-campaign-targeting-android-users-nhttps-a3b2931590cc`
- OPERATES_IN -> country: `turkey`

