# SideWinder, Rattlesnake

## Aliases
- SideWinder
- Rattlesnake
- Razor Tiger
- T-APT-04
- APT-C-17
- Hardcore Nationalist
- HN2
- APT-Q-39
- BabyElephant
- GroupA21
- G0121

## Description
(Kaspersky) An actor mainly targeting Pakistan military targets, active since at least 2012. We have low confidence that this malware might be authored by an Indian company. To spread the malware, they use unique implementations to leverage the exploits of known vulnerabilities (such as CVE-2017-11882) and later deploy a Powershell payload in the final stages.

## Motivation
- Information theft and espionage

## Known Tools
- [BroStealer](../tools/brostealer.md) (used by 1 threat actors)
- [callCam](../tools/callcam.md) (used by 1 threat actors)
- [Capriccio RAT](../tools/capriccio-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BroStealer](../tools/brostealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[callCam](../tools/callcam.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Capriccio RAT](../tools/capriccio-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-03', 'activity': 'First Active Attack Exploiting CVE-2019-2215 Found on Google Play, Linked to SideWinder APT Group\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/first-active-attack-exploiting-cve-2019-2215-found-on-google-play-linked-to-sidewinder-apt-group/'}
- {'date': '2021-06', 'activity': 'Old Snake, New Skin: Analysis of SideWinder APT activity between June and November 2021\nhttps://www.group-ib.com/resources/research-hub/sidewinder-apt/'}
- {'date': '2022-03', 'activity': 'SideWinder’s malicious document, which also exploit the Russia-Ukraine conflict, was uploaded to VT in the middle of March.\nhttps://research.checkpoint.com/2022/state-sponsored-attack-groups-capitalise-on-russia-ukraine-war-for-cyber-espionage/'}
- {'date': '2022-05', 'activity': 'Group-IB Threat Intelligence researchers have discovered a new malicious infrastructure and a custom tool of the APT group SideWinder\nhttps://blog.group-ib.com/sidewinder-antibot'}
- {'date': '2022-11', 'activity': 'SideWinder Uses Server-side Polymorphism to Attack Pakistan Government Officials — and Is Now Targeting Turkey\nhttps://blogs.blackberry.com/en/2023/05/sidewinder-uses-server-side-polymorphism-to-target-pakistan'}
- {'date': '2023-10', 'activity': 'SideWinder Utilizes New Infrastructure to Target Ports and Maritime Facilities in the Mediterranean Sea\nhttps://blogs.blackberry.com/en/2024/07/sidewinder-targets-ports-and-maritime-facilities-in-the-mediterranean-sea'}
- {'date': '2024', 'activity': 'SideWinder targets the maritime and nuclear sectors with an updated toolset\nhttps://securelist.com/sidewinder-apt-updates-its-toolset-and-targets-nuclear-sector/115847/'}

## Countries
- India

## Sectors
- Defense
- Government
- Maritime and Shipbuilding

## References
- https://securelist.com/apt-trends-report-q1-2018/85280/
- https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/fireeye-sidewinder-targeted-attack.pdf
- https://medium.com/@Sebdraven/apt-sidewinder-tricks-powershell-anti-forensics-and-execution-side-loading-5bc1a7e7c84c
- https://s.tencent.com/research/report/479.html
- https://s.tencent.com/research/report/659.html
- https://cdn-cybersecurity.att.com/docs/global-perspective-of-the-sidewinder-apt.pdf
- https://thehackernews.com/2022/05/sidewinder-hackers-launched-over-1000.html
- https://www.neosecuretendencias2021.com/assets/pdfs/crowdstrike/2021%20Global%20Threat%20Report%20FINAL%20.pdf
- https://www.group-ib.com/blog/hunting-sidewinder/
- https://securelist.com/sidewinder-apt/114089/

## Graph Relationships
- USES -> tool: `brostealer`
- USES -> tool: `callcam`
- USES -> tool: `capriccio-rat`
- RELATED_TO -> operation: `date-2019-03-activity-first-active-attack-exploiting-cve-2019-2215-found-on-google-e39fca36bd09`
- RELATED_TO -> operation: `date-2021-06-activity-old-snake-new-skin-analysis-of-sidewinder-apt-activity-betwee-c12ec039ac3d`
- RELATED_TO -> operation: `date-2022-03-activity-sidewinder-s-malicious-document-which-also-exploit-the-russia-cc91b74d8314`
- RELATED_TO -> operation: `date-2022-05-activity-group-ib-threat-intelligence-researchers-have-discovered-a-ne-410a7af5a757`
- RELATED_TO -> operation: `date-2022-11-activity-sidewinder-uses-server-side-polymorphism-to-attack-pakistan-g-13d735982381`
- RELATED_TO -> operation: `date-2023-10-activity-sidewinder-utilizes-new-infrastructure-to-target-ports-and-ma-64d8f02dcbd8`
- RELATED_TO -> operation: `date-2024-activity-sidewinder-targets-the-maritime-and-nuclear-sectors-with-an-upda-94201d62c546`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `maritime-and-shipbuilding`
- OPERATES_IN -> country: `india`

