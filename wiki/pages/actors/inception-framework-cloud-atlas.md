# Inception Framework, Cloud Atlas

## Aliases
- Inception Framework
- Cloud Atlas
- Oxygen
- ATK 116
- Blue Odin
- The Rocra
- Clean Ursa
- G0100

## Description
(Symantec) Researchers from Blue Coat Labs have identified the emergence of a previously undocumented attack framework that is being used to launch highly targeted attacks in order to gain access to, and extract confidential information from, victims’ computers. Because of the many layers used in the design of the malware, we’ve named it Inception—a reference to the 2010 movie “Inception” about a thief who entered peoples’ dreams and stole secrets from their subconscious. Targets include individuals in strategic positions: Executives in important businesses such as oil, finance and engineering, military officers, embassy personnel and government officials. The Inception attacks began by focusing on targets primarily located in Russia or related to Russian interests, but have since spread to targets in other locations around the world.  The preferred malware delivery method is via phishing emails containing trojanized documents.

• Initially targeted at Russia, but expanding globally
• Masterful identity cloaking and diversionary tactics
• Clean and elegant code suggesting strong backing and top-tier talent
• Includes malware targeting mobile devices: Android, Blackberry and iOS
• Using a free cloud hosting service based in Sweden for command and control

## Motivation
- Information theft and espionage

## Known Tools
- [Inception](../tools/inception.md) (used by 1 threat actors)
- [Lastacloud](../tools/lastacloud.md) (used by 1 threat actors)
- [many-0-day-exploits](../tools/many-0-day-exploits.md) (used by 1 threat actors)
- [PowerShower](../tools/powershower.md) (used by 1 threat actors)
- [VBShower](../tools/vbshower.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Inception](../tools/inception.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Lastacloud](../tools/lastacloud.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[many-0-day-exploits](../tools/many-0-day-exploits.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PowerShower](../tools/powershower.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VBShower](../tools/vbshower.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2012-10', 'activity': 'Operation “RedOctober”\nIn October 2012, Kaspersky Lab’s Global Research & Analysis Team initiated a new threat research after a series of attacks against computer networks of various international diplomatic service agencies. A large scale cyber-espionage network was revealed and analyzed during the investigation, which we called “Red October” (after famous novel “The Hunt For The Red October”).\nhttps://securelist.com/red-october-diplomatic-cyber-attacks-investigation/36740/#8'}
- {'date': '2014-05', 'activity': 'Hiding Behind Proxies\nSince 2014, Symantec has found evidence of a steady stream of attacks from the Inception Framework targeted at organizations on several continents. As time has gone by, the group has become ever more secretive, hiding behind an increasingly complex framework of proxies and cloud services.\nhttps://www.symantec.com/blogs/threat-intelligence/inception-framework-hiding-behind-proxies'}
- {'date': '2014-08', 'activity': 'Operation “Cloud Atlas”\nIn August 2014, some of our users observed targeted attacks with a variation of CVE-2012-0158 and an unusual set of malware. We did a quick analysis of the malware and it immediately stood out because of certain unusual things that are not very common in the APT world.\nhttps://securelist.com/cloud-atlas-redoctober-apt-is-back-in-style/68083/'}
- {'date': '2018-10', 'activity': 'This blog describes attacks against European targets observed in October 2018, using CVE-2017-11882 and a new PowerShell backdoor we’re calling POWERSHOWER due to the attention to detail in terms of cleaning up after itself, along with the malware being written in PowerShell.\nhttps://unit42.paloaltonetworks.com/unit42-inception-attackers-target-europe-year-old-office-vulnerability/'}
- {'date': '2019', 'activity': 'During its recent campaigns, Cloud Atlas used a new “polymorphic” infection chain relying no more on PowerShower directly after infection, but executing a polymorphic HTA hosted on a remote server, which is used to drop three different files on the local system.\nhttps://securelist.com/recent-cloud-atlas-activity/92016/'}
- {'date': '2022-02', 'activity': 'Cloud Atlas targets entities in Russia and Belarus amid the ongoing war in Ukraine\nhttps://research.checkpoint.com/2022/cloud-atlas-targets-entities-in-russia-and-belarus-amid-the-ongoing-war-in-ukraine/'}
- {'date': '2023-12', 'activity': 'Cyber-espionage group Cloud Atlas targets Russian companies with war-related phishing attacks\nhttps://therecord.media/cloud-atlas-targets-russian-orgs-war-phishing'}
- {'date': '2024', 'activity': 'Cloud Atlas seen using a new tool in its attacks\nhttps://securelist.com/cloud-atlas-attacks-with-new-backdoor-vbcloud/115103/'}

## Countries
- Russia

## Sectors
- Aerospace
- Defense
- Embassies
- Energy
- Engineering
- Financial
- Government
- Oil and gas
- Research

## References
- https://www.symantec.com/connect/blogs/blue-coat-exposes-inception-framework-very-sophisticated-layered-malware-attack-targeted-milit
- https://www.akamai.com/uk/en/multimedia/documents/white-paper/upnproxy-blackhat-proxies-via-nat-injections-white-paper.pdf

## Graph Relationships
- USES -> tool: `inception`
- USES -> tool: `lastacloud`
- USES -> tool: `powershower`
- USES -> tool: `vbshower`
- USES -> tool: `many-0-day-exploits`
- RELATED_TO -> operation: `date-2012-10-activity-operation-redoctober-nin-october-2012-kaspersky-lab-s-global-fe76530ca6a1`
- RELATED_TO -> operation: `date-2014-05-activity-hiding-behind-proxies-nsince-2014-symantec-has-found-evidence-e8af1797019c`
- RELATED_TO -> operation: `date-2014-08-activity-operation-cloud-atlas-nin-august-2014-some-of-our-users-obser-5f227f728f5e`
- RELATED_TO -> operation: `date-2018-10-activity-this-blog-describes-attacks-against-european-targets-observed-6e3780203b59`
- RELATED_TO -> operation: `date-2019-activity-during-its-recent-campaigns-cloud-atlas-used-a-new-polymorphic-i-d1d61227b399`
- RELATED_TO -> operation: `date-2022-02-activity-cloud-atlas-targets-entities-in-russia-and-belarus-amid-the-o-66ca94d54e55`
- RELATED_TO -> operation: `date-2023-12-activity-cyber-espionage-group-cloud-atlas-targets-russian-companies-w-475e270a7db7`
- RELATED_TO -> operation: `date-2024-activity-cloud-atlas-seen-using-a-new-tool-in-its-attacks-nhttps-secureli-e4181a9ab5e6`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `research`
- OPERATES_IN -> country: `russia`

