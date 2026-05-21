# Donot Team

## Aliases
- APT-C-35
- SectorE02
- Mint Tempest
- Origami Elephant

## Description
(ASERT) In late January 2018, ASERT discovered a new modular malware framework we call “yty”. The framework shares a striking resemblance to the EHDevel framework. We believe with medium confidence that a team we call internally as “Donot Team” is responsible for the new malware and will resume targeting of South Asia.

In a likely effort to disguise the malware and its operations, the authors coded several references into the malware for football—it is unclear whether they mean American football or soccer. The theme may allow the network traffic to fly under the radar.

The actors use false personas to register their domains instead of opting for privacy protection services.  Depending on the registrar service chosen, this could be seen as another cost control measure.  The actors often used typo-squatting to slightly alter a legitimate domain name. In contrast, the registration information used accurate spelling, possibly indicating the domain naming was intentional, typos included. Each unique registrant usually registered only a few domains, but mistakenly reused phone numbers or the registration data portrayed a similar pattern across domains.

## Motivation
- Information theft and espionage

## Known Tools
- [BackConfig](../tools/backconfig.md) (used by 2 threat actors)
- [EHDevel](../tools/ehdevel.md) (used by 1 threat actors)
- [yty](../tools/yty.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BackConfig](../tools/backconfig.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation HangOver, Monsoon, Viceroy Tiger](../actors/operation-hangover-monsoon-viceroy-tiger.md)
- **[EHDevel](../tools/ehdevel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[yty](../tools/yty.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-03', 'activity': 'From March to July this year, the ThreatRecon team noticed a spear phishing campaign by the SectorE02 group going on against the Government of Pakistan and organizations there related to defense and intelligence.\nhttps://threatrecon.nshc.net/2019/08/02/sectore02-updates-yty-framework-in-new-targeted-campaign-against-pakistan-government/'}
- {'date': '2019-04', 'activity': 'StealJob: New Android Malware\nRecently, we have observed a large-scale upgrade of its malicious Android APK framework to make it more stable and practical. Since the new APK framework is quite different from the one used in the past, we named it as StealJob since “job” is frequently used in the code.\nhttps://ti.360.net/blog/articles/stealjob-new-android-malware-used-by-donot-apt-group-en/'}
- {'date': '2019-12', 'activity': 'Togo: Prominent activist targeted with Indian-made spyware linked to notorious hacker group\nhttps://www.amnesty.org/en/latest/news/2021/10/togo-activist-targeted-with-spyware-by-notorious-hacker-group/'}
- {'date': '2020-05', 'activity': 'An Indicator From Twitter Brings The Donot Android Espionage Group Back Into Focus\nhttps://www.riskiq.com/blog/external-threat-management/donot-mobile-malware-espionage/'}
- {'date': '2020', 'activity': 'ESET researchers take a deep look into recent attacks carried out by Donot Team throughout 2020 and 2021, targeting government and military entities in several South Asian countries\nhttps://www.welivesecurity.com/2022/01/18/donot-go-do-not-respawn/'}
- {'date': '2022-08', 'activity': 'APT-C-35 Gets a New Upgrade\nhttps://blog.morphisec.com/apt-c-35-new-windows-framework-revealed'}
- {'date': '2023-06', 'activity': 'DoNot APT Elevates its Tactics by Deploying Malicious Android Apps on Google Play Store\nhttps://www.cyfirma.com/outofband/donot-apt-elevates-its-tactics-by-deploying-malicious-android-apps-on-google-play-store/'}
- {'date': '2024-10', 'activity': 'Android Malware in DONOT APT Operations\nhttps://www.cyfirma.com/research/android-malware-in-donot-apt-operations/'}

## Countries
- India

## Sectors
- Embassies
- Defense
- Government

## References
- https://ti.360.net/blog/articles/donot-group-is-targeting-pakistani-businessman-working-in-china-en/
- https://www.netscout.com/blog/asert/donot-team-leverages-new-modular-malware-framework-south-asia
- http://blog.ptsecurity.com/2019/11/studying-donot-team.html
- https://www.trellix.com/blogs/research/from-click-to-compromise-unveiling-the-sophisticated-attack-of-donot-apt-group-on-southern-european-government-entities/

## Graph Relationships
- USES -> tool: `backconfig`
- USES -> tool: `ehdevel`
- USES -> tool: `yty`
- RELATED_TO -> operation: `date-2019-03-activity-from-march-to-july-this-year-the-threatrecon-team-noticed-a-s-89b6c74a05d5`
- RELATED_TO -> operation: `date-2019-04-activity-stealjob-new-android-malware-nrecently-we-have-observed-a-lar-f6770d0c53c5`
- RELATED_TO -> operation: `date-2019-12-activity-togo-prominent-activist-targeted-with-indian-made-spyware-lin-2a5e3e2bee72`
- RELATED_TO -> operation: `date-2020-05-activity-an-indicator-from-twitter-brings-the-donot-android-espionage-a3b75579e3ef`
- RELATED_TO -> operation: `date-2020-activity-eset-researchers-take-a-deep-look-into-recent-attacks-carried-ou-37b2adba8dac`
- RELATED_TO -> operation: `date-2022-08-activity-apt-c-35-gets-a-new-upgrade-nhttps-blog-morphisec-com-apt-c-3-e5e81da9a3ef`
- RELATED_TO -> operation: `date-2023-06-activity-donot-apt-elevates-its-tactics-by-deploying-malicious-android-c0785fbfa0ba`
- RELATED_TO -> operation: `date-2024-10-activity-android-malware-in-donot-apt-operations-nhttps-www-cyfirma-co-cef2c0dfd4ab`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `india`

