# Bahamut

## Aliases
- None

## Description
(Bellingcat) Bahamut was first noticed when it targeted a Middle Eastern human rights activist in the first week of January 2017. Later that month, the same tactics and patterns were seen in attempts against an Iranian women’s activist – an individual commonly targeted by Iranian actors, such as {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}} and the {{Sima}} campaign documented in our 2016 Black Hat talk. Recurrent patterns in hostnames, registrations, and phishing scripts provided a strong link between the two incidents, and older attempts were found that directly overlapped with these attacks. Over the course of the following months, several more attempts against the same individuals were observed, intended to steal credentials for iCloud and Gmail accounts.

Bahamut was also observed engaging in reconnaissance and counter-reconnaissance attempts, intended to harvest IP addresses of emails accounts. One attempt impersonated BBC News Alerts, using timely content related to the diplomatic conflict between Qatar and other Gulf states as bait. This message used external images embedded in the email to track where the lure would be opened.

## Motivation
- Information theft and espionage

## Known Tools
- [Bahamut](../tools/bahamut.md) (used by 2 threat actors)
- [DownPaper](../tools/downpaper.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Bahamut](../tools/bahamut.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
- **[DownPaper](../tools/downpaper.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)

## Related Groups
- None

## Operations
- {'date': '2016-12', 'activity': 'Beginning in December 2016, unconnected Middle Eastern human rights activists began to receive spear-phishing messages in English and Persian that were not related to any previously-known groups. These attempts differed from other tactics seen by us elsewhere, such as those connected to Iran, with better attention paid to the operation of the campaign.\nhttps://www.bellingcat.com/news/mena/2017/06/12/bahamut-pursuing-cyber-espionage-actor-middle-east/'}
- {'date': '2017-10', 'activity': 'For three months there was no apparent further activity from the actor. However, in the same week of September a series of spear-phishing attempts once again targeted a set of otherwise unrelated individuals, employing the same tactics as before. Bahamut remains active, and its operations are more extensive than first disclosed.\nhttps://www.bellingcat.com/resources/case-studies/2017/10/27/bahamut-revisited-cyber-espionage-middle-east-south-asia/'}
- {'date': '2018-06', 'activity': 'Cisco Talos has identified a highly targeted campaign against 13 iPhones which appears to be focused on India. The attacker deployed an open-source mobile device management (MDM) system to control enrolled devices.\nhttps://blog.talosintelligence.com/2018/07/Mobile-Malware-Campaign-uses-Malicious-MDM.html'}
- {'date': '2018-07', 'activity': 'Android-based malware with some similarities to the iOS malware we identified. That post kickstarted our investigation into any potential overlap between these campaigns and how they are potentially linked.\nThe new MDM platform we identified has similar victimology with Middle Eastern targets, namely Qatar, using a U.K. mobile number issued from LycaMobile. Bahamut targeted similar Qatar-based individuals during their campaign.\nhttps://blog.talosintelligence.com/2018/07/Mobile-Malware-Campaign-uses-Malicious-MDM-Part2.html'}
- {'date': '2020-06', 'activity': 'Bahamut Possibly Responsible for Multi-Stage Infection Chain Campaign\nhttps://www.anomali.com/blog/bahamut-possibly-responsible-for-multi-stage-infection-chain-campaign'}
- {'date': '2021-08', 'activity': 'Bahamut Threat Group Targeting Users Through Phishing Campaign\nhttps://blog.cyble.com/2021/08/10/bahamut-threat-group-targeting-users-through-phishing-campaign/'}
- {'date': '2022-01', 'activity': 'Bahamut cybermercenary group targets Android users with fake VPN apps\nhttps://www.welivesecurity.com/2022/11/23/bahamut-cybermercenary-group-targets-android-users-fake-vpn-apps/'}
- {'date': '2022-04', 'activity': 'Bahamut Android Malware returns with New Spying Capabilities\nhttps://blog.cyble.com/2022/06/29/bahamut-android-malware-returns-with-new-spying-capabilities/'}
- {'date': '2022-11', 'activity': 'APT Bahamut Attacks Indian Intelligence Operative using Android Malware\nhttps://www.cyfirma.com/outofband/apt-bahamut-attacks-indian-intelligence-operative-using-android-malware/'}
- {'date': '2023-07', 'activity': 'APT Bahamut Targets Individuals with Android Malware Using Spear Messaging\nhttps://www.cyfirma.com/outofband/apt-bahamut-targets-individuals-with-android-malware-using-spear-messaging/'}

## Countries
- [Middle East]

## Sectors
- Political, economic and social

## References
- https://www.bellingcat.com/news/mena/2017/06/12/bahamut-pursuing-cyber-espionage-actor-middle-east/
- https://www.blackberry.com/us/en/forms/enterprise/bahamut-report

## Graph Relationships
- USES -> tool: `bahamut`
- USES -> tool: `downpaper`
- RELATED_TO -> operation: `date-2016-12-activity-beginning-in-december-2016-unconnected-middle-eastern-human-r-108a9a69aa45`
- RELATED_TO -> operation: `date-2017-10-activity-for-three-months-there-was-no-apparent-further-activity-from-b37058f0f6dd`
- RELATED_TO -> operation: `date-2018-06-activity-cisco-talos-has-identified-a-highly-targeted-campaign-against-a98bdbea7a0b`
- RELATED_TO -> operation: `date-2018-07-activity-android-based-malware-with-some-similarities-to-the-ios-malwa-adc53f877be9`
- RELATED_TO -> operation: `date-2020-06-activity-bahamut-possibly-responsible-for-multi-stage-infection-chain-94a4745e362b`
- RELATED_TO -> operation: `date-2021-08-activity-bahamut-threat-group-targeting-users-through-phishing-campaig-503d76467e8d`
- RELATED_TO -> operation: `date-2022-01-activity-bahamut-cybermercenary-group-targets-android-users-with-fake-9bcc98b56510`
- RELATED_TO -> operation: `date-2022-04-activity-bahamut-android-malware-returns-with-new-spying-capabilities-d1f48f6adf64`
- RELATED_TO -> operation: `date-2022-11-activity-apt-bahamut-attacks-indian-intelligence-operative-using-andro-daf141762220`
- RELATED_TO -> operation: `date-2023-07-activity-apt-bahamut-targets-individuals-with-android-malware-using-sp-1341ed6b99d4`
- TARGETS -> sector: `political-economic-and-social`
- OPERATES_IN -> country: `middle-east`

