# Venom Spider, Golden Chickens

## Aliases
- Venom Spider
- Golden Chickens
- TA4557

## Description
(Proofpoint) Since the middle of 2018, Proofpoint has been tracking campaigns abusing legitimate messaging services, offering fake jobs, and repeatedly following up via email to ultimately deliver the More_eggs backdoor. These campaigns primarily targeted US companies in various industries including retail, entertainment, pharmacy, and others that commonly employ online payments, such as online shopping portals.

The actor sending these campaigns attempts to establish rapport with potential victims by abusing LinkedIn’s direct messaging service. In direct follow-up emails, the actor pretends to be from a staffing company with an offer of employment. In many cases, the actor supports the campaigns with fake websites that impersonate legitimate staffing companies. These websites, however, host the malicious payloads. In other cases, the actor uses a range of malicious attachments to distribute More_eggs.

Taurus Loader has been observed to distribute GandCrab and Sodinokibi ({{Pinchy Spider, Gold Southfield}}) and Trickbot ({{Wizard Spider, Gold Blackburn}}), as well as their own tool More_eggs.

## Motivation
- Financial gain

## Known Tools
- [More_eggs](../tools/more-eggs.md) (used by 4 threat actors)
- [TerraStealer](../tools/terrastealer.md) (used by 3 threat actors)
- [Taurus Loader](../tools/taurus-loader.md) (used by 2 threat actors)
- [TerraPreter](../tools/terrapreter.md) (used by 2 threat actors)
- [TerraTV](../tools/terratv.md) (used by 2 threat actors)
- [ThreatKit](../tools/threatkit.md) (used by 2 threat actors)
- [VenomKit](../tools/venomkit.md) (used by 2 threat actors)
- [lite_more_eggs](../tools/lite-more-eggs.md) (used by 1 threat actors)
- [TerraCrypt](../tools/terracrypt.md) (used by 1 threat actors)
- [TerraLogger](../tools/terralogger.md) (used by 1 threat actors)
- [TerraRecon](../tools/terrarecon.md) (used by 1 threat actors)
- [TerraWiper](../tools/terrawiper.md) (used by 1 threat actors)
- [VenomLNK](../tools/venomlnk.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[More_eggs](../tools/more-eggs.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [Evilnum](../actors/evilnum.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[TerraStealer](../tools/terrastealer.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[Taurus Loader](../tools/taurus-loader.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
- **[TerraPreter](../tools/terrapreter.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
- **[TerraTV](../tools/terratv.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
- **[ThreatKit](../tools/threatkit.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
- **[VenomKit](../tools/venomkit.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
- **[lite_more_eggs](../tools/lite-more-eggs.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TerraCrypt](../tools/terracrypt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TerraLogger](../tools/terralogger.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TerraRecon](../tools/terrarecon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TerraWiper](../tools/terrawiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VenomLNK](../tools/venomlnk.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-02', 'activity': 'Phishers Target Anti-Money Laundering Officers at U.S. Credit Unions\nhttps://krebsonsecurity.com/2019/02/phishers-target-anti-money-laundering-officers-at-u-s-credit-unions/'}
- {'date': '2023-10', 'activity': 'Venom Spider Uses Server-Side Polymorphism to Weave a Web Around Victims\nhttps://arcticwolf.com/resources/blog/venom-spider-uses-server-side-polymorphism-to-weave-a-web-around-victims/'}
- {'date': '2025-01', 'activity': 'TerraStealerV2 and TerraLogger: Golden Chickens’ New Malware Families Discovered\nhttps://go.recordedfuture.com/hubfs/reports/cta-2025-0501.pdf'}

## Countries
- Russia

## Sectors
- Entertainment
- Financial
- Pharmaceutical
- Retail

## References
- https://quointelligence.eu/2018/11/golden-chickens-uncovering-a-malware-as-a-service-maas-provider-and-two-new-threat-actors-using/
- https://medium.com/@quoscient/golden-chickens-uncovering-a-malware-as-a-service-maas-provider-and-two-new-threat-actors-using-61cf0cb87648
- https://quointelligence.eu/2020/01/the-chicken-keeps-laying-new-eggs-uncovering-new-gc-maas-tools-used-by-top-tier-threat-actors/
- https://www.proofpoint.com/us/threat-insight/post/fake-jobs-campaigns-delivering-moreeggs-backdoor-fake-job-offers
- https://www.esentire.com/web-native-pages/unmasking-venom-spider
- https://www.esentire.com/web-native-pages/the-hunt-for-venom-spider-part-2

## Graph Relationships
- USES -> tool: `lite-more-eggs`
- USES -> tool: `more-eggs`
- USES -> tool: `taurus-loader`
- USES -> tool: `terracrypt`
- USES -> tool: `terralogger`
- USES -> tool: `terrapreter`
- USES -> tool: `terrarecon`
- USES -> tool: `terrastealer`
- USES -> tool: `terratv`
- USES -> tool: `terrawiper`
- USES -> tool: `threatkit`
- USES -> tool: `venomkit`
- USES -> tool: `venomlnk`
- RELATED_TO -> operation: `date-2019-02-activity-phishers-target-anti-money-laundering-officers-at-u-s-credit-7a8429c3fe46`
- RELATED_TO -> operation: `date-2023-10-activity-venom-spider-uses-server-side-polymorphism-to-weave-a-web-aro-193eb798face`
- RELATED_TO -> operation: `date-2025-01-activity-terrastealerv2-and-terralogger-golden-chickens-new-malware-fa-24af87e486c2`
- TARGETS -> sector: `entertainment`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `russia`

