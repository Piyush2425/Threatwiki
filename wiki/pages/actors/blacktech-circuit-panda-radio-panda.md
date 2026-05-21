# BlackTech, Circuit Panda, Radio Panda

## Aliases
- BlackTech
- Circuit Panda
- Radio Panda
- Palmerworm
- TEMP.Overboard
- T-APT-03
- Red Djinn
- Manga Taurus
- Earth Hundun
- Canary Typhoon
- G0098

## Description
(Trend Micro) BlackTech is a cyber espionage group operating against targets in East Asia, particularly Taiwan, and occasionally, Japan and Hong Kong. Based on the mutexes and domain names of some of their C&C servers, BlackTech’s campaigns are likely designed to steal their target’s technology.

Following their activities and evolving tactics and techniques helped us uncover the proverbial red string of fate that connected three seemingly disparate campaigns: PLEAD, Shrouded Crossbow, and of late, Waterbear.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [BendyBear](../tools/bendybear.md) (used by 1 threat actors)
- [BIFROST](../tools/bifrost.md) (used by 1 threat actors)
- [Bluether](../tools/bluether.md) (used by 1 threat actors)
- [DRIGO](../tools/drigo.md) (used by 1 threat actors)
- [Flagpro](../tools/flagpro.md) (used by 1 threat actors)
- [Gh0stTimes](../tools/gh0sttimes.md) (used by 1 threat actors)
- [IconDown](../tools/icondown.md) (used by 1 threat actors)
- [KIVARS](../tools/kivars.md) (used by 1 threat actors)
- [PLEAD](../tools/plead.md) (used by 1 threat actors)
- [XBOW](../tools/xbow.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +49 more groups
- **[BendyBear](../tools/bendybear.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BIFROST](../tools/bifrost.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Bluether](../tools/bluether.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DRIGO](../tools/drigo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Flagpro](../tools/flagpro.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Gh0stTimes](../tools/gh0sttimes.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IconDown](../tools/icondown.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KIVARS](../tools/kivars.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PLEAD](../tools/plead.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XBOW](../tools/xbow.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2010', 'activity': 'Operation “Shrouded Crossbow”\nThis campaign, first observed in 2010, is believed to be operated by a well-funded group given how it appeared to have purchased the source code of the BIFROST backdoor, which the operators enhanced and created other tools from. Shrouded Crossbow targeted privatized agencies and government contractors as well as enterprises in the consumer electronics, computer, healthcare, and financial industries.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/following-trail-blacktech-cyber-espionage-campaigns/'}
- {'date': '2012', 'activity': 'Operation “PLEAD”\nPLEAD is an information theft campaign with a penchant for confidential documents. Active since 2012, it has so far targeted Taiwanese government agencies and private organizations.'}
- {'date': '2014', 'activity': 'Operation “Waterbear”\nWaterbear has actually been operating for a long time. The campaign’s name is based on its malware’s capability to equip additional functions remotely.'}
- {'date': '2018-07', 'activity': 'ESET researchers have discovered a new malware campaign misusing stolen digital certificates.\nWe spotted this malware campaign when our systems marked several files as suspicious. Interestingly, the flagged files were digitally signed using a valid D-Link Corporation code-signing certificate. The exact same certificate had been used to sign non-malicious D-Link software; therefore, the certificate was likely stolen.\nhttps://www.welivesecurity.com/2018/07/09/certificates-stolen-taiwanese-tech-companies-plead-malware-campaign/'}
- {'date': '2019-04', 'activity': 'At the end of April 2019, ESET researchers utilizing ESET telemetry observed multiple attempts to deploy Plead malware in an unusual way. Specifically, the Plead backdoor was created and executed by a legitimate process named AsusWSPanel.exe. This process belongs to the Windows client for a cloud storage service called ASUS WebStorage.\nhttps://www.welivesecurity.com/2019/05/14/plead-malware-mitm-asus-webstorage/'}
- {'date': '2019-12', 'activity': '[…] in one of its recent campaigns, we’ve discovered a piece of Waterbear payload with a brand-new purpose: hiding its network behaviors from a specific security product by API hooking techniques. In our analysis, we have discovered that the security vendor is APAC-based, which is consistent with BlackTech’s targeted countries.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/waterbear-is-back-uses-api-hooking-to-evade-security-product-detection/'}
- {'date': '2020', 'activity': 'The addition of a US target to this campaign suggests the group is expanding campaigns to embrace a wider, more geographically diverse set of targets in their quest to steal information – although the full motivations remain unclear.\nhttps://www.zdnet.com/article/these-hackers-have-spent-months-hiding-out-in-company-networks-undetected/'}
- {'date': '2020-08', 'activity': 'BendyBear: Novel Chinese Shellcode Linked With Cyber Espionage Group BlackTech\nhttps://unit42.paloaltonetworks.com/bendybear-shellcode-blacktech/'}
- {'date': '2020-10', 'activity': 'Flagpro: The new malware used by BlackTech\nhttps://insight-jp.nttsecurity.com/post/102hf3q/flagpro-the-new-malware-used-by-blacktech'}

## Countries
- China

## Sectors
- Construction
- Financial
- Government
- Healthcare
- Media
- Technology

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/following-trail-blacktech-cyber-espionage-campaigns/
- https://www.trendmicro.com/en_us/research/24/d/earth-hundun-waterbear-deuterbear.html
- https://www.trendmicro.com/en_us/research/24/e/earth-hundun-2.html

## Graph Relationships
- USES -> tool: `bendybear`
- USES -> tool: `bifrost`
- USES -> tool: `bluether`
- USES -> tool: `drigo`
- USES -> tool: `flagpro`
- USES -> tool: `gh0sttimes`
- USES -> tool: `icondown`
- USES -> tool: `kivars`
- USES -> tool: `plead`
- USES -> tool: `xbow`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2010-activity-operation-shrouded-crossbow-nthis-campaign-first-observed-in-201-b9f8bbf4e959`
- RELATED_TO -> operation: `date-2012-activity-operation-plead-nplead-is-an-information-theft-campaign-with-a-p-db63502d0527`
- RELATED_TO -> operation: `date-2014-activity-operation-waterbear-nwaterbear-has-actually-been-operating-for-a-aa11beac956a`
- RELATED_TO -> operation: `date-2018-07-activity-eset-researchers-have-discovered-a-new-malware-campaign-misus-2a0c6844399d`
- RELATED_TO -> operation: `date-2019-04-activity-at-the-end-of-april-2019-eset-researchers-utilizing-eset-tele-f9321826984f`
- RELATED_TO -> operation: `date-2019-12-activity-in-one-of-its-recent-campaigns-we-ve-discovered-a-piece-of-wa-466d78bbb3b6`
- RELATED_TO -> operation: `date-2020-activity-the-addition-of-a-us-target-to-this-campaign-suggests-the-group-48040a26fe80`
- RELATED_TO -> operation: `date-2020-08-activity-bendybear-novel-chinese-shellcode-linked-with-cyber-espionage-148cc4e4a880`
- RELATED_TO -> operation: `date-2020-10-activity-flagpro-the-new-malware-used-by-blacktech-nhttps-insight-jp-n-01ad201d6c1e`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

