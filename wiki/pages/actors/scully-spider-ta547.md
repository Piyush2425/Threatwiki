# Scully Spider, TA547

## Aliases
- Scully Spider
- TA547

## Description
(Proofpoint) TA547 is responsible for many other campaigns since at least November 2017. The other campaigns by the actor were often localized to countries such as Australia, Germany, the United Kingdom, and Italy. Delivered malware included ZLoader (a.k.a. Terdot), Gootkit, Ursnif, Corebot, Panda Banker, Atmos, Mazar Bot, and Red Alert Android malware.

It is worth noting that samples of DanaBot found in a public malware repository contained different campaign IDs (the “a=” parameter) than the ones we observed in the wild, suggesting that there may be activity other than that which we observed.

Finally, we should mention that DanaBot bears some similarities in its technical implementation and choices of technology to earlier malware, in particular Reveton and CryptXXX [1], which were also written in Delphi and communicated using raw TCP to port 443. These malware strains also featured similarities in the style of C&C traffic.

DanaBot has been observed to be distributed by Smoke Loader (operated by {{Smoky Spider}}).

DanaBot itself has been observed to distribute CoreBot ({{Boson Spider}}), GandCrab and Sodinokibi ({{Pinchy Spider, Gold Southfield}}) and TrickBot ({{Wizard Spider, Gold Blackburn}}).

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [LummaC2](../tools/lummac2.md) (used by 4 threat actors)
- [NetSupport Manager](../tools/netsupport-manager.md) (used by 4 threat actors)
- [Rhadamanthys](../tools/rhadamanthys.md) (used by 2 threat actors)
- [Stealc](../tools/stealc.md) (used by 2 threat actors)
- [DanaBot](../tools/danabot.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[LummaC2](../tools/lummac2.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Angry Likho](../actors/angry-likho.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Scattered Spider](../actors/scattered-spider.md)
- **[NetSupport Manager](../tools/netsupport-manager.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [CoralRaider](../actors/coralraider.md)
  - [FIN7](../actors/fin7.md)
  - [TA511](../actors/ta511.md)
- **[Rhadamanthys](../tools/rhadamanthys.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [CoralRaider](../actors/coralraider.md)
- **[Stealc](../tools/stealc.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Scattered Spider](../actors/scattered-spider.md)
- **[DanaBot](../tools/danabot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-09', 'activity': 'Recently, we have spotted a surge in activity of DanaBot, a stealthy banking Trojan discovered earlier this year. The malware, first observed in campaigns targeting Australia and later Poland, has apparently expanded further, with campaigns popping up in Italy, Germany, Austria, and as of September 2018, Ukraine.\nhttps://www.welivesecurity.com/2018/09/21/danabot-targeting-europe-adds-new-features/'}
- {'date': '2018-11', 'activity': 'DanaBot appears to have outgrown the banking Trojan category. According to our research, its operators have recently been experimenting with cunning email-address-harvesting and spam-sending features, capable of misusing webmail accounts of existing victims for further malware distribution.\nhttps://www.welivesecurity.com/2018/12/06/danabot-evolves-beyond-banking-trojan-new-spam/'}
- {'date': '2019-01', 'activity': 'The fast-evolving, modular Trojan DanaBot has undergone further changes, with the latest version featuring an entirely new communication protocol. The protocol, introduced to DanaBot at the end of January 2019, adds several layers of encryption to DanaBot’s C&C communication.\nhttps://www.welivesecurity.com/2019/02/07/danabot-updated-new-cc-communication/'}
- {'date': '2019-04', 'activity': 'DanaBot Demands a Ransom Payment\nhttps://research.checkpoint.com/2019/danabot-demands-a-ransom-payment/'}
- {'date': '2019-09', 'activity': 'Like most of the other notable banking trojans, DanaBot continues to shift tactics and evolve in order to stay relevant. F5 malware researchers first noticed these shifting tactics in September 2019, however, it is possible they began even earlier.\nhttps://www.f5.com/labs/articles/threat-intelligence/danabot-s-new-tactics-and-targets-arrive-in-time-for-peak-phishi'}
- {'date': '2024-03', 'activity': 'Security Brief: TA547 Targets German Organizations with Rhadamanthys Stealer\nhttps://www.proofpoint.com/us/blog/threat-insight/security-brief-ta547-targets-german-organizations-rhadamanthys-stealer'}

## Countries
- [Unknown]

## Sectors
- Financial

## References
- https://www.proofpoint.com/us/threat-insight/post/danabot-new-banking-trojan-surfaces-down-under-0
- https://h3collective.io/review-of-a-danabot-infection/
- https://www.fortinet.com/blog/threat-research/breakdown-of-a-targeted-danabot-attack.html

## Graph Relationships
- USES -> tool: `danabot`
- USES -> tool: `lummac2`
- USES -> tool: `netsupport-manager`
- USES -> tool: `rhadamanthys`
- USES -> tool: `stealc`
- RELATED_TO -> operation: `date-2018-09-activity-recently-we-have-spotted-a-surge-in-activity-of-danabot-a-ste-e226db0b3207`
- RELATED_TO -> operation: `date-2018-11-activity-danabot-appears-to-have-outgrown-the-banking-trojan-category-7281b2fb04fb`
- RELATED_TO -> operation: `date-2019-01-activity-the-fast-evolving-modular-trojan-danabot-has-undergone-furthe-6f13bca35684`
- RELATED_TO -> operation: `date-2019-04-activity-danabot-demands-a-ransom-payment-nhttps-research-checkpoint-c-a4e21d16b581`
- RELATED_TO -> operation: `date-2019-09-activity-like-most-of-the-other-notable-banking-trojans-danabot-contin-eda8c8ae783e`
- RELATED_TO -> operation: `date-2024-03-activity-security-brief-ta547-targets-german-organizations-with-rhadam-99920945d688`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `unknown`

