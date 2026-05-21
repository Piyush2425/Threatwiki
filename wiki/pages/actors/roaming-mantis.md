# Roaming Mantis

## Aliases
- Roaming Mantis Group
- Shaoye

## Description
(Kaspersky) In March 2018, Japanese media reported the hijacking of DNS settings on routers located in Japan, redirecting users to malicious IP addresses. The redirection led to the installation of Trojanized applications named facebook.apk and chrome.apk that contained Android Trojan-Banker. According to our telemetry data, this malware was detected more than 6,000 times, though the reports came from just 150 unique users (from February 9 to April 9, 2018). Of course, this is down to the nature of the malware distribution, but it also suggests a very painful experience for some users, who saw the same malware appear again and again in their network. More than half of the detections were observed targeting the Asian region.

During our research we received some invaluable information about the true scale of this attack. There were thousands of daily connections to the command and control (C2) infrastructure, with the device locale for the majority of victims set to Korean. Since we didn’t find a pre-existing name for this malware operation, we decided to assign a new one for future reference. Based on its propagation via smartphones roaming between Wi-Fi networks, potentially carrying and spreading the infection, we decided to call it ‘Roaming Mantis’.

## Motivation
- Financial crime

## Known Tools
- [Roaming Mantis](../tools/roaming-mantis.md) (used by 1 threat actors)
- [SmsSpy](../tools/smsspy.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Roaming Mantis](../tools/roaming-mantis.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SmsSpy](../tools/smsspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-02', 'activity': 'Roaming Mantis malware is designed for distribution through a simple, but very efficient trick based on a technique known as DNS hijacking. When a user attempts to access any website via a compromised router, they will be redirected to a malicious website.\nhttps://securelist.com/roaming-mantis-uses-dns-hijacking-to-infect-android-smartphones/85178/'}
- {'date': '2018-05', 'activity': 'In May, while monitoring Roaming Mantis, aka MoqHao and XLoader, we observed significant changes in their M.O. The group’s activity expanded geographically and they broadened their attack/evasion methods. Their landing pages and malicious apk files now support 27 languages covering Europe and the Middle East. In addition, the criminals added a phishing option for iOS devices, and crypto-mining capabilities for the PC.\nhttps://securelist.com/roaming-mantis-dabbles-in-mining-and-phishing-multilingually/85607/'}
- {'date': '2018-09', 'activity': 'In addition, they have started using web crypto-mining for PC, and an Apple phishing page for iOS devices.\nhttps://securelist.com/roaming-mantis-part-3/88071/'}
- {'date': '2019-02', 'activity': 'According to our detection data, new variants of sagawa.apk Type A (Trojan-Dropper.AndroidOS.Wroba.g) have been detected in the wild, based on our KSN data from February 25, 2019 to March 20, 2019.\nhttps://securelist.com/roaming-mantis-part-iv/90332/'}
- {'date': '2019-06', 'activity': 'Roaming Mantis: a new phishing method targets a Japanese MNO\nhttps://hackmd.io/@ninoseki/Bkw66OhAN'}
- {'date': '2019-08', 'activity': 'The McAfee mobile research team has found a new type of Android malware for the MoqHao phishing campaign (a.k.a. XLoader and Roaming Mantis) targeting Korean and Japanese users. A series of attack campaigns are still active, mainly targeting Japanese users. The new spyware has very different payloads from the existing MoqHao samples.\nhttps://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-related-android-spyware-targeting-japan-and-korea-found-on-google-play/'}
- {'date': '2020-02', 'activity': 'The group’s attack methods have improved and new targets continuously added in order to steal more funds. The attackers’ focus has also shifted to techniques that avoid tracking and research: whitelist for distribution, analysis environment detection and so on.\nhttps://securelist.com/roaming-mantis-part-v/96250/'}
- {'date': '2020-06', 'activity': 'The RoamingMantis Group’s Expansion to European Apple Accounts and Android Devices\nhttps://medium.com/csis-techblog/the-roamingmantis-groups-expansion-to-european-apple-accounts-and-android-devices-e6381723c681'}
- {'date': '2021-01', 'activity': 'Roaming Mantis Amplifies Smishing Campaign with OS-Specific Android Malware\nhttps://www.mcafee.com/blogs/other-blogs/mcafee-labs/roaming-mantis-amplifies-smishing-campaign-with-os-specific-android-malware/'}
- {'date': '2021', 'activity': 'Roaming Mantis reaches Europe\nhttps://securelist.com/roaming-mantis-reaches-europe/105596/'}
- {'date': '2022', 'activity': 'Roaming Mantis implements new DNS changer in its malicious mobile app in 2022\nhttps://securelist.com/roaming-mantis-dns-changer-in-malicious-mobile-app/108464/'}
- {'date': '2022-07', 'activity': 'Ongoing Roaming Mantis smishing campaign targeting France\nhttps://blog.sekoia.io/ongoing-roaming-mantis-smishing-campaign-targeting-france/'}

## Countries
- [Unknown]

## Sectors
- None

## References
- https://www.kaspersky.com/blog/roaming-mantis-malware/22427/
- https://blog.trendmicro.com/trendlabs-security-intelligence/new-version-of-xloader-that-disguises-as-android-apps-and-an-ios-profile-holds-new-links-to-fakespy/
- https://blog.threatstop.com/over-120-malicious-domains-discovered-in-analysis-on-new-roaming-mantis-campaign

## Graph Relationships
- USES -> tool: `roaming-mantis`
- USES -> tool: `smsspy`
- RELATED_TO -> operation: `date-2018-02-activity-roaming-mantis-malware-is-designed-for-distribution-through-a-17a5e5be4770`
- RELATED_TO -> operation: `date-2018-05-activity-in-may-while-monitoring-roaming-mantis-aka-moqhao-and-xloader-4c29fe717200`
- RELATED_TO -> operation: `date-2018-09-activity-in-addition-they-have-started-using-web-crypto-mining-for-pc-e439d2a31305`
- RELATED_TO -> operation: `date-2019-02-activity-according-to-our-detection-data-new-variants-of-sagawa-apk-ty-f3c942c47040`
- RELATED_TO -> operation: `date-2019-06-activity-roaming-mantis-a-new-phishing-method-targets-a-japanese-mno-n-5bf86ce477b9`
- RELATED_TO -> operation: `date-2019-08-activity-the-mcafee-mobile-research-team-has-found-a-new-type-of-andro-c859fb3862cc`
- RELATED_TO -> operation: `date-2020-02-activity-the-group-s-attack-methods-have-improved-and-new-targets-cont-1fc3b5204782`
- RELATED_TO -> operation: `date-2020-06-activity-the-roamingmantis-group-s-expansion-to-european-apple-account-40fa998cfc3a`
- RELATED_TO -> operation: `date-2021-01-activity-roaming-mantis-amplifies-smishing-campaign-with-os-specific-a-658e2f634874`
- RELATED_TO -> operation: `date-2021-activity-roaming-mantis-reaches-europe-nhttps-securelist-com-roaming-mant-b8c3f0764d9a`
- RELATED_TO -> operation: `date-2022-activity-roaming-mantis-implements-new-dns-changer-in-its-malicious-mobil-f016d4fac8c3`
- RELATED_TO -> operation: `date-2022-07-activity-ongoing-roaming-mantis-smishing-campaign-targeting-france-nht-692c473abe30`
- OPERATES_IN -> country: `unknown`

