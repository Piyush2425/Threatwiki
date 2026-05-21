# Bamboo Spider, TA544

## Aliases
- Bamboo Spider
- TA544

## Description
Zeus Panda, Panda Banker, or Panda is a variant of the original Zeus under the banking Trojan category. Its discovery was in 2016 in Brazil around the time of the Olympic Games. The majority of the code is derived from the original Zeus trojan, and maintains the coding to carry out man-in-the-browser, keystroke logging, and form grabbing attacks. ZeuS Panda launches attack campaigns with a variety of exploit kits and loaders by way of drive-by downloads and phishing emails, and also hooking internet search results to infected pages. Stealth capabilities make not only detecting but analyzing the malware difficult.

GozNym has been observed to be distributed via the {{Avalanche}} botnet.

Zeus Panda has been observed to be distributed by Emotet (operated by {{Mummy Spider, TA542}}), Smoke Loader (operated by {{Smoky Spider}}), Cutwail (operated by {{Narwhal Spider}}) and Kelihos (operated by {{Zombie Spider}}).

## Motivation
- Financial crime

## Known Tools
- [Smoke Loader](../tools/smoke-loader.md) (used by 4 threat actors)
- [Gozi ISFB](../tools/gozi-isfb.md) (used by 3 threat actors)
- [Chthonic](../tools/chthonic.md) (used by 2 threat actors)
- [Nymaim](../tools/nymaim.md) (used by 2 threat actors)
- [Zeus Panda](../tools/zeus-panda.md) (used by 2 threat actors)
- [GozNym](../tools/goznym.md) (used by 1 threat actors)
- [URLZone](../tools/urlzone.md) (used by 1 threat actors)
- [Zeus OpenSSL](../tools/zeus-openssl.md) (used by 1 threat actors)
- [ZLoader](../tools/zloader.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Smoke Loader](../tools/smoke-loader.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Smoky Spider](../actors/smoky-spider.md)
  - [TA516](../actors/ta516.md)
  - [TA530](../actors/ta530.md)
- **[Gozi ISFB](../tools/gozi-isfb.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [TA530](../actors/ta530.md)
  - [TA554](../actors/ta554.md)
- **[Chthonic](../tools/chthonic.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA516](../actors/ta516.md)
- **[Nymaim](../tools/nymaim.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA530](../actors/ta530.md)
- **[Zeus Panda](../tools/zeus-panda.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA516](../actors/ta516.md)
- **[GozNym](../tools/goznym.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[URLZone](../tools/urlzone.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Zeus OpenSSL](../tools/zeus-openssl.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ZLoader](../tools/zloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016-04', 'activity': 'Attacks against more than 24 U.S. and Canadian banks\nhttps://securityintelligence.com/meet-goznym-the-banking-malware-offspring-of-gozi-isfb-and-nymaim/'}
- {'date': '2016-04', 'activity': 'Attacks on banks in Poland\nhttps://threatpost.com/attackers-behind-goznym-trojan-set-sights-on-europe/117647/'}
- {'date': '2016-06', 'activity': 'Attacks on banks in the USA\nhttps://www.computerworld.com/article/3088102/goznym-trojan-targets-business-accounts-at-major-us-banks.html'}
- {'date': '2016-06', 'activity': 'LinkedIn information used to spread banking malware in the Netherlands\nhttps://blog.fox-it.com/2016/06/07/linkedin-information-used-to-spread-banking-malware-in-the-netherlands/'}
- {'date': '2016-07', 'activity': 'Zeus Panda Delivered By Sundown - Targets UK Banks\nhttps://www.forcepoint.com/tr/blog/x-labs/zeus-panda-delivered-sundown-targets-uk-banks'}
- {'date': '2016-08', 'activity': 'Banking Trojan Zeus Panda shambles into Brazil ahead of Olympics\nhttps://techcrunch.com/2016/08/04/banking-trojan-zeus-panda-shambles-into-brazil-ahead-of-olympics/'}
- {'date': '2016-08', 'activity': 'Attacks on banks in Germany\nhttps://threatpost.com/goznym-banking-trojan-targeting-german-banks/120075/'}
- {'date': '2017-10', 'activity': 'Poisoning the Well: Banking Trojan Targets Google Search Results\nhttps://blog.talosintelligence.com/2017/11/zeus-panda-campaign.html'}
- {'date': '2017-12', 'activity': 'Zeus Panda Banking Trojan Targets Online Holiday Shoppers\nhttps://www.proofpoint.com/us/threat-insight/post/zeus-panda-banking-trojan-targets-online-holiday-shoppers\nhttps://blog.fox-it.com/2017/12/12/criminals-in-a-festive-mood/'}
- {'date': '2018-03', 'activity': 'Panda Banker Zeros in on Japanese Targets\nhttps://www.netscout.com/blog/asert/panda-banker-zeros-japanese-targets'}
- {'date': '2018-06', 'activity': 'Zeus Panda Advanced Banking Trojan Gets Creative to Scam Affluent Victims in Italy\nhttps://cofense.com/zeus-panda-advanced-banking-trojan-gets-creative-scam-affluent-victims-italy/'}
- {'date': '2018-07', 'activity': 'Emotet infection traffic with Zeus Panda Banker\nhttps://www.malware-traffic-analysis.net/2018/07/19/index.html'}
- {'date': '2018-08', 'activity': 'For the past weeks our Threat Intelligence team has been following an enxtesive campaign, possibly operated by the same group, targeting a large amount of financial institutions, cyptocurrency wallets and the occasional Google and Apple accounts.\nhttps://reaqta.com/2018/09/global-malware-campaign-using-zeus-panda/'}
- {'date': '2020-03', 'activity': 'Zeus Sphinx Trojan Awakens Amidst Coronavirus Spam Frenzy\nhttps://securityintelligence.com/posts/zeus-sphinx-trojan-awakens-amidst-coronavirus-spam-frenzy/'}
- {'date': '2020-05', 'activity': 'Zeus Sphinx Back in Business: Some Core Modifications Arise\nhttps://securityintelligence.com/posts/zeus-sphinx-back-in-business-some-core-modifications-arise/'}
- {'date': '2021-09', 'activity': 'TA544 Targets Italian Organizations with Ursnif Malware\nhttps://www.proofpoint.com/us/blog/security-briefs/ta544-targets-italian-organizations-ursnif-malware'}

## Countries
- [Unknown]

## Sectors
- Financial
- Hospitality
- IT
- Manufacturing
- Retail
- Technology

## References
- None

## Graph Relationships
- USES -> tool: `chthonic`
- USES -> tool: `gozi-isfb`
- USES -> tool: `goznym`
- USES -> tool: `nymaim`
- USES -> tool: `zeus-openssl`
- USES -> tool: `zeus-panda`
- USES -> tool: `smoke-loader`
- USES -> tool: `urlzone`
- USES -> tool: `zloader`
- RELATED_TO -> operation: `date-2016-04-activity-attacks-against-more-than-24-u-s-and-canadian-banks-nhttps-se-6d521dac692d`
- RELATED_TO -> operation: `date-2016-04-activity-attacks-on-banks-in-poland-nhttps-threatpost-com-attackers-be-4e02fd8827b2`
- RELATED_TO -> operation: `date-2016-06-activity-attacks-on-banks-in-the-usa-nhttps-www-computerworld-com-arti-16efb8772c3f`
- RELATED_TO -> operation: `date-2016-06-activity-linkedin-information-used-to-spread-banking-malware-in-the-ne-d38b6d4005e1`
- RELATED_TO -> operation: `date-2016-07-activity-zeus-panda-delivered-by-sundown-targets-uk-banks-nhttps-www-f-84e1fb13ccd6`
- RELATED_TO -> operation: `date-2016-08-activity-banking-trojan-zeus-panda-shambles-into-brazil-ahead-of-olymp-5cf599553df2`
- RELATED_TO -> operation: `date-2016-08-activity-attacks-on-banks-in-germany-nhttps-threatpost-com-goznym-bank-57b173bf18c4`
- RELATED_TO -> operation: `date-2017-10-activity-poisoning-the-well-banking-trojan-targets-google-search-resul-8109223a4544`
- RELATED_TO -> operation: `date-2017-12-activity-zeus-panda-banking-trojan-targets-online-holiday-shoppers-nht-4d5fdacb2156`
- RELATED_TO -> operation: `date-2018-03-activity-panda-banker-zeros-in-on-japanese-targets-nhttps-www-netscout-e4d62f41f82e`
- RELATED_TO -> operation: `date-2018-06-activity-zeus-panda-advanced-banking-trojan-gets-creative-to-scam-affl-7da598cf57ee`
- RELATED_TO -> operation: `date-2018-07-activity-emotet-infection-traffic-with-zeus-panda-banker-nhttps-www-ma-14fbaa71d3d8`
- RELATED_TO -> operation: `date-2018-08-activity-for-the-past-weeks-our-threat-intelligence-team-has-been-foll-1f11b417d630`
- RELATED_TO -> operation: `date-2020-03-activity-zeus-sphinx-trojan-awakens-amidst-coronavirus-spam-frenzy-nht-bbe61bf973e6`
- RELATED_TO -> operation: `date-2020-05-activity-zeus-sphinx-back-in-business-some-core-modifications-arise-nh-c6ce3b3693c0`
- RELATED_TO -> operation: `date-2021-09-activity-ta544-targets-italian-organizations-with-ursnif-malware-nhttp-58483c9015d8`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

