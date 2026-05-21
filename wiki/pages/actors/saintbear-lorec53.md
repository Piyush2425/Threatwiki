# SaintBear, Lorec53

## Aliases
- SaintBear
- Ember Bear
- TA471
- UNC2589
- Lorec53
- UAC-0056
- Nodaria
- FROZENVISTA
- Storm-0587
- Nascent Ursa
- G1003

## Description
(NSFOCUS) In July 2021, several phishing documents created in Georgian were discovered by NSFOCUS Security Labs. In these phishing documents, the attackers used current political hotspots in Georgia to create bait and deliver a secret stealing Trojan to specifically targeted victims aiming to steal various documents from their computers. Correlation analysis shows that this phishing campaign and an earlier phishing attack against the Ukrainian government came from the same unknown threat entity, most likely composed of Russian hackers. From April to July of 2021, the group launched several phishing attacks applying a large number of network resources located in Russia. In order to facilitate ongoing tracking, NSFOCUS Security Labs has tentatively dubbed the hacker group Lorec53 by extracting special names from related Trojans.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Graphiron](../tools/graphiron.md) (used by 1 threat actors)
- [GraphSteel](../tools/graphsteel.md) (used by 1 threat actors)
- [GrimPlant](../tools/grimplant.md) (used by 1 threat actors)
- [OutSteel](../tools/outsteel.md) (used by 1 threat actors)
- [SaintBot](../tools/saintbot.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[Graphiron](../tools/graphiron.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GraphSteel](../tools/graphsteel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GrimPlant](../tools/grimplant.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OutSteel](../tools/outsteel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SaintBot](../tools/saintbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-02', 'activity': 'Spear Phishing Attacks Target Organizations in Ukraine, Payloads Include the Document Stealer OutSteel and the Downloader SaintBot\nhttps://unit42.paloaltonetworks.com/ukraine-targeted-outsteel-saintbot/'}
- {'date': '2022-03', 'activity': 'Ukraine’s CERT Warns Threat Actors For Fake AV Updates\nhttps://www.socinvestigation.com/ukraines-cert-warns-russian-threat-actors-for-fake-av-updates/'}
- {'date': '2022-03', 'activity': 'Cobalt Strikes again: UAC-0056 continues to target Ukraine in its latest campaign\nhttps://blog.malwarebytes.com/threat-intelligence/2022/07/cobalt-strikes-again-uac-0056-continues-to-target-ukraine-in-its-latest-campaign/'}
- {'date': '2022-10', 'activity': 'Graphiron: New Russian Information Stealing Malware Deployed Against Ukraine\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/nodaria-ukraine-infostealer'}

## Countries
- Russia

## Sectors
- Energy
- Financial
- Government
- Media
- Transportation

## References
- https://nsfocusglobal.com/apt-retrospection-lorec53-an-active-russian-hack-group-launched-phishing-attacks-against-georgian-government/
- https://www.crowdstrike.com/blog/who-is-ember-bear/
- https://services.google.com/fh/files/blogs/google_fog_of_war_research_report.pdf

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `graphiron`
- USES -> tool: `graphsteel`
- USES -> tool: `grimplant`
- USES -> tool: `outsteel`
- USES -> tool: `saintbot`
- RELATED_TO -> operation: `date-2022-02-activity-spear-phishing-attacks-target-organizations-in-ukraine-payloa-2b7d4df3be42`
- RELATED_TO -> operation: `date-2022-03-activity-ukraine-s-cert-warns-threat-actors-for-fake-av-updates-nhttps-ab95cc4a9ce6`
- RELATED_TO -> operation: `date-2022-03-activity-cobalt-strikes-again-uac-0056-continues-to-target-ukraine-in-e2f5351f9937`
- RELATED_TO -> operation: `date-2022-10-activity-graphiron-new-russian-information-stealing-malware-deployed-a-2def246a1d19`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `russia`

