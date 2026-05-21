# Bitter

## Aliases
- T-APT-17
- TA397
- G1002

## Description
(Forcepoint) Forcepoint Security Labs recently encountered a strain of attacks that appear to target Pakistani nationals. We named the attack “BITTER” based on the network communication header used by the latest variant of remote access tool (RAT) used.

Our investigation indicates that the campaign has existed since at least November 2013 but has remained active until today.

## Motivation
- Information theft and espionage

## Known Tools
- [ArtraDownloader](../tools/artradownloader.md) (used by 2 threat actors)
- [BitterRAT](../tools/bitterrat.md) (used by 1 threat actors)
- [Dracarys](../tools/dracarys.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ArtraDownloader](../tools/artradownloader.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
- **[BitterRAT](../tools/bitterrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Dracarys](../tools/dracarys.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2013-11', 'activity': 'Spear-phishing emails are used to target prospective BITTER victims. The campaign predominantly used the older, relatively popular Microsoft Office exploit, CVE-2012-0158, in order to download and execute a RAT binary from a website.\nhttps://www.forcepoint.com/blog/x-labs/bitter-targeted-attack-against-pakistan'}
- {'date': '2016-06', 'activity': 'Recently, 360 Threat Intelligence Center found a series of targeted attacks against Pakistan targets. Attacker exploited one vulnerability (CVE-2017-12824) of InPage to craft bait documents (.inp).\nhttps://ti.360.net/blog/articles/analysis-of-targeted-attack-against-pakistan-by-exploiting-inpage-vulnerability-and-related-apt-groups-english/'}
- {'date': '2018-09', 'activity': 'Starting in September 2018 and continuing through the beginning of 2019, BITTER launched a wave of attacks targeting Pakistan and Saudi Arabia. This is the first reported instance of BITTER targeting Saudi Arabia. Details surrounding these attacks and the three ArtraDownloader variants observed are described below.\nhttps://unit42.paloaltonetworks.com/multiple-artradownloader-variants-used-by-bitter-to-target-pakistan/'}
- {'date': '2019-05', 'activity': 'The Anomali Threat Research Team discovered a phishing site impersonating a login page for the Ministry of Foreign Affairs of the People’s Republic of China email service. When visitors attempt to login to the fraudulent page, they are presented with a pop-up verification message asking users to close their windows and continue browsing.\nhttps://www.anomali.com/blog/suspected-bitter-apt-continues-targeting-government-of-china-and-chinese-organizations#When:19:24:00Z'}
- {'date': '2020-12', 'activity': 'Windows kernel zero-day exploit (CVE-2021-1732) is used by BITTER APT in targeted attack\nhttps://ti.dbappsecurity.com.cn/blog/index.php/2021/02/10/windows-kernel-zero-day-exploit-is-used-by-bitter-apt-in-targeted-attack/'}
- {'date': '2021-08', 'activity': "Cisco Talos has observed an ongoing malicious campaign since August 2021 from the Bitter APT group that appears to target users in Bangladesh, a change from the attackers' usual victims.\nhttps://blog.talosintelligence.com/2022/05/bitter-apt-adds-bangladesh-to-their.html"}
- {'date': '2022-05', 'activity': 'Bitter APT continues to target Bangladesh\nhttps://www.secuinfra.com/en/techtalk/whatever-floats-your-boat-bitter-apt-continues-to-target-bangladesh/'}
- {'date': '2022-08', 'activity': 'Bitter APT group using “Dracarys” Android Spyware\nhttps://blog.cyble.com/2022/08/09/bitter-apt-group-using-dracarys-android-spyware/'}
- {'date': '2023-04', 'activity': 'Bitter Group Distributes CHM Malware to Chinese Organizations\nhttps://asec.ahnlab.com/en/51043/'}
- {'date': '2024-11', 'activity': 'Hidden in Plain Sight: TA397’s New Attack Chain Delivers Espionage RATs\nhttps://www.proofpoint.com/us/blog/threat-insight/hidden-plain-sight-ta397s-new-attack-chain-delivers-espionage-rats'}

## Countries
- [South Asia]

## Sectors
- Energy
- Engineering
- Government

## References
- https://unit42.paloaltonetworks.com/multiple-artradownloader-variants-used-by-bitter-to-target-pakistan/
- https://www.proofpoint.com/us/blog/threat-insight/bitter-end-unraveling-eight-years-espionage-antics-part-one
- https://www.threatray.com/blog/the-bitter-end-unraveling-eight-years-of-espionage-antics-part-two

## Graph Relationships
- USES -> tool: `artradownloader`
- USES -> tool: `bitterrat`
- USES -> tool: `dracarys`
- RELATED_TO -> operation: `date-2013-11-activity-spear-phishing-emails-are-used-to-target-prospective-bitter-v-7062692267bc`
- RELATED_TO -> operation: `date-2016-06-activity-recently-360-threat-intelligence-center-found-a-series-of-tar-f8d98b2f17bf`
- RELATED_TO -> operation: `date-2018-09-activity-starting-in-september-2018-and-continuing-through-the-beginni-715d5a973337`
- RELATED_TO -> operation: `date-2019-05-activity-the-anomali-threat-research-team-discovered-a-phishing-site-i-aab3675c85d5`
- RELATED_TO -> operation: `date-2020-12-activity-windows-kernel-zero-day-exploit-cve-2021-1732-is-used-by-bitt-e420f8393a81`
- RELATED_TO -> operation: `date-2021-08-activity-cisco-talos-has-observed-an-ongoing-malicious-campaign-since-04d81e797736`
- RELATED_TO -> operation: `date-2022-05-activity-bitter-apt-continues-to-target-bangladesh-nhttps-www-secuinfr-6a8fa87a1001`
- RELATED_TO -> operation: `date-2022-08-activity-bitter-apt-group-using-dracarys-android-spyware-nhttps-blog-c-1824aad0e70b`
- RELATED_TO -> operation: `date-2023-04-activity-bitter-group-distributes-chm-malware-to-chinese-organizations-604e8702414b`
- RELATED_TO -> operation: `date-2024-11-activity-hidden-in-plain-sight-ta397-s-new-attack-chain-delivers-espio-1eb3fc1b2328`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `south-asia`

