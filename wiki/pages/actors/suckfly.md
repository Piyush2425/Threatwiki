# Suckfly

## Aliases
- G0039

## Description
(Symantec) In March 2016, Symantec published a blog on Suckfly, an advanced cyberespionage group that conducted attacks against a number of South Korean organizations to steal digital certificates. Since then we have identified a number of attacks over a two-year period, beginning in April 2014, which we attribute to Suckfly. The attacks targeted high-profile targets, including government and commercial organizations. These attacks occurred in several different countries, but our investigation revealed that the primary targets were individuals and organizations primarily located in India.

While there have been several Suckfly campaigns that infected organizations with the group’s custom malware Backdoor.Nidiran, the Indian targets show a greater amount of post-infection activity than targets in other regions. This suggests that these attacks were part of a planned operation against specific targets in India.

## Motivation
- Information theft and espionage

## Known Tools
- [Windows Credentials Editor](../tools/windows-credentials-editor.md) (used by 9 threat actors)
- [gsecdump](../tools/gsecdump.md) (used by 7 threat actors)
- [Nidiran](../tools/nidiran.md) (used by 1 threat actors)
- [smbscan](../tools/smbscan.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Windows Credentials Editor](../tools/windows-credentials-editor.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN5](../actors/fin5.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [Gallium](../actors/gallium.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[gsecdump](../tools/gsecdump.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Night Dragon](../actors/night-dragon.md)
  - [PittyTiger, Pitty Panda](../actors/pittytiger-pitty-panda.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[Nidiran](../tools/nidiran.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[smbscan](../tools/smbscan.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014-04', 'activity': 'The first known Suckfly campaign began in April of 2014. During our investigation of the campaign, we identified a number of global targets across several industries who were attacked in 2015. Many of the targets we identified were well known commercial organizations located in India.\nhttps://www.symantec.com/connect/blogs/indian-organizations-targeted-suckfly-attacks'}
- {'date': '2015 Late', 'activity': 'We discovered Suckfly, an advanced threat group, conducting targeted attacks using multiple stolen certificates, as well as hacktools and custom malware. The group had obtained the certificates through pre-attack operations before commencing targeted attacks against a number of government and commercial organizations spread across multiple continents over a two-year period. This type of activity and the malicious use of stolen certificates emphasizes the importance of safeguarding certificates to prevent them from being used maliciously.\nhttps://www.symantec.com/connect/blogs/suckfly-revealing-secret-life-your-code-signing-certificates'}

## Countries
- China

## Sectors
- Entertainment
- Financial
- Government
- Healthcare
- Media
- Shipping and Logistics
- E-commerce, Software development and Video game development

## References
- None

## Graph Relationships
- USES -> tool: `gsecdump`
- USES -> tool: `nidiran`
- USES -> tool: `smbscan`
- USES -> tool: `windows-credentials-editor`
- RELATED_TO -> operation: `date-2014-04-activity-the-first-known-suckfly-campaign-began-in-april-of-2014-durin-5c83123c8b3a`
- RELATED_TO -> operation: `date-2015-late-activity-we-discovered-suckfly-an-advanced-threat-group-conducting-t-5c2962fc838a`
- TARGETS -> sector: `entertainment`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `e-commerce-software-development-and-video-game-development`
- OPERATES_IN -> country: `china`

