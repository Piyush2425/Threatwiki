# Winnti Group, Wicked Panda

## Aliases
- Winnti Group
- Wicked Panda
- Leopard Typhoon
- G0044

## Description
Winnti Group is a threat group with Chinese origins that has been active since at least 2010. The group has heavily targeted the gaming industry, but it has also expanded the scope of its targeting. Some reporting suggests a number of other groups, including {{APT 41}}, {{Axiom, Group 72}}, {{APT 17, Deputy Dog, Elderwood, Sneaky Panda}}, and {{Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon}}, are closely linked to or overlap with Winnti Group.

(Trend Micro) The group behind the Winnti malware (which we will call the Winnti group for brevity) sprung up as a band of traditional cyber crooks, comprising black hats whose technical skills were employed to perpetrate financial fraud. Based on the use of domain names they registered, the group started out in the business of fake/rogue anti-virus products in 2007. In 2009, the Winnti group shifted to targeting gaming companies in South Korea using a self-named data- and file-stealing malware.

The group, which was primarily motivated by profit, is noted for utilizing self-developed technically-proficient tools for their attacks. They once attacked a game server to illicitly farm in-game currency (“gaming gold”, which also has real-world value) and stole source codes of online game projects. The group also engaged in the theft of digital certificates which they then used to sign their malware to make them stealthier. The Winnti group diversified its targets to include enterprises such as those in pharmaceutics and telecommunications. The group has since earned infamy for being involved in malicious activities associated with targeted attacks, such as deploying spear-phishing campaigns and building a backdoor.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [FunnySwitch](../tools/funnyswitch.md) (used by 4 threat actors)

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
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PassCV](../actors/passcv.md)
  - +3 more groups
- **[FunnySwitch](../tools/funnyswitch.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)

## Related Groups
- None

## Operations
- {'date': '2010', 'activity': 'HBGary investigated an information security incident at an American video game company.'}
- {'date': '2011', 'activity': 'In the autumn of 2011, a Trojan was detected on a huge number of computers – all of them linked by the fact that they were used by players of a popular online game. It emerged that the piece of malware landed on users’ computers as part of a regular update from the game’s official update server. Some even suspected that the publisher itself was spying on players. However, it later became clear that the malicious program ended up on the users’ computers by mistake: the cybercriminals were in fact targeting the companies that develop and release computer games.\nhttps://securelist.com/winnti-more-than-just-a-game/37029/'}
- {'date': '2011', 'activity': 'For example, by 2011, one of their victims was Gameforge, a company that offers so-called freemium games: while playing the games is free, it is possible to buy virtual items/money with real money.The Winnti hackers were able to directly access Gameforge’s databases and modify accounts to become ‘virtually’ richer.\nhttps://media.cert.europa.eu/static/MEMO/2019/TLP-WHITE-CERT-EU-MEMO-190725-1.pdf'}
- {'date': '2014 Summer', 'activity': 'The Winnti hackers broke into Henkel’s network in 2014. We have three files showing that this happened.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2014-08', 'activity': 'This time the operators put such tag in the configuration and it turned out to be the name of the well-known global pharmaceutical company headquartered in Europe.\nhttps://securelist.com/games-are-over/70991/'}
- {'date': '2015', 'activity': 'The hackers behind Winnti have also set their sights on Japan’s biggest chemical company, Shin-Etsu Chemical. We have in our hands several varieties of the 2015 malware which was most likely used for the attack.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2015-07', 'activity': 'A BASF spokeswoman tells us in an email that in July 2015, hackers had successfully overcome “the first levels” of defense.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2015-10', 'activity': 'Breach of a Vietnamese gaming company\nhttps://blog.vsec.com.vn/apt/initial-winnti-analysis-against-vietnam-game-company.html\nDuring the investigation, a Linux version of Winnti was found.\nhttps://medium.com/chronicle-blog/winnti-more-than-just-windows-and-gates-e4f03436031a'}
- {'date': '2016-02', 'activity': 'Breach of German Steelmaker ThyssenKrupp\nhttps://www.dw.com/en/thyssenkrupp-victim-of-cyber-attack/a-36695341'}
- {'date': '2016-06', 'activity': 'According to Siemens, they were penetrated by the hackers in June 2016.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2016 Summer', 'activity': 'In the case of another Japanese company, Sumitomo Electric, Winnti apparently penetrated their networks during the summer of 2016.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2017-03', 'activity': 'Recently, the Winnti group, a threat actor with a past of traditional cybercrime –particularly with financial fraud, has been seen abusing GitHub by turning it into a conduit for the command and control (C&C) communications of their seemingly new backdoor (detected by Trend Micro as BKDR64_WINNTI.ONM).\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/winnti-abuses-github/'}
- {'date': '2018-04', 'activity': 'Breach of German chemicals giant Bayer\nhttps://www.dw.com/en/bayer-points-finger-at-wicked-panda-in-cyberattack/a-48196004'}
- {'date': '2018-11', 'activity': 'Breach of Swiss drug maker Roche\nhttps://www.reuters.com/article/us-germany-cyber/basf-siemens-henkel-roche-target-of-cyber-attacks-idUSKCN1UJ147'}
- {'date': '2019 Early', 'activity': 'Covestro is regarded as Germany’s most successful spin-off in the recent past. Up until June 2019, they had at least two systems on which the Winnti malware had been installed.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2019 Early', 'activity': 'Another manufacturer of adhesives, Bostik of France, was infected with Winnti in early 2019.\nhttps://web.br.de/interaktiv/winnti/english/'}
- {'date': '2019', 'activity': 'Lion Air, Marriott and Valve declined to comment or were not immediately available for comment\nhttps://www.reuters.com/article/us-germany-cyber/basf-siemens-henkel-roche-target-of-cyber-attacks-idUSKCN1UJ147'}
- {'date': '2019 Late', 'activity': 'Breach of German chemicals company Lanxess\nhttps://www.tagesschau.de/investigativ/ndr/hackerangriff-chemieunternehmen-101.html'}
- {'date': '2020-02', 'activity': 'Based on previous knowledge and targeting of the Winnti Group, we assess that this sample was likely used to target Gravity Co., Ltd., a South Korean video game company. The company is known for its Massive Multiplayer Online Role Playing Game (MMORPG) Ragnarok Online, which is also offered as a mobile application.\nhttps://quointelligence.eu/2020/04/winnti-group-insights-from-the-past/'}
- {'date': '2021-03', 'activity': 'Exchange servers under siege from at least 10 APT groups\nhttps://www.welivesecurity.com/2021/03/10/exchange-servers-under-siege-10-apt-groups/'}

## Countries
- China

## Sectors
- Online video game companies
- Aviation
- Defense
- Education
- Financial
- Government
- Healthcare
- Pharmaceutical
- Technology
- Telecommunications

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/pigs-malware-examining-possible-member-winnti-group/
- https://securelist.com/winnti-more-than-just-a-game/37029/
- https://401trg.com/burning-umbrella/
- https://www.blackberry.com/us/en/pdfviewer?file=/content/dam/blackberry-com/asset/enterprise/pdf/direct/report-bb-decade-of-the-rats.pdf

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `funnyswitch`
- USES -> tool: `winnti`
- RELATED_TO -> operation: `date-2010-activity-hbgary-investigated-an-information-security-incident-at-an-ameri-5bad6ce98f09`
- RELATED_TO -> operation: `date-2011-activity-in-the-autumn-of-2011-a-trojan-was-detected-on-a-huge-number-of-bb2c596e5616`
- RELATED_TO -> operation: `date-2011-activity-for-example-by-2011-one-of-their-victims-was-gameforge-a-company-3520971b638a`
- RELATED_TO -> operation: `date-2014-summer-activity-the-winnti-hackers-broke-into-henkel-s-network-in-2014-we-2508124331b5`
- RELATED_TO -> operation: `date-2014-08-activity-this-time-the-operators-put-such-tag-in-the-configuration-and-defc0b91d7f8`
- RELATED_TO -> operation: `date-2015-activity-the-hackers-behind-winnti-have-also-set-their-sights-on-japan-s-f3b15f246133`
- RELATED_TO -> operation: `date-2015-07-activity-a-basf-spokeswoman-tells-us-in-an-email-that-in-july-2015-hac-0111c5dad181`
- RELATED_TO -> operation: `date-2015-10-activity-breach-of-a-vietnamese-gaming-company-nhttps-blog-vsec-com-vn-1ae6158117bb`
- RELATED_TO -> operation: `date-2016-02-activity-breach-of-german-steelmaker-thyssenkrupp-nhttps-www-dw-com-en-429c02b2f2ce`
- RELATED_TO -> operation: `date-2016-06-activity-according-to-siemens-they-were-penetrated-by-the-hackers-in-j-b4d4cc7bd742`
- RELATED_TO -> operation: `date-2016-summer-activity-in-the-case-of-another-japanese-company-sumitomo-electric-0142d8bb879e`
- RELATED_TO -> operation: `date-2017-03-activity-recently-the-winnti-group-a-threat-actor-with-a-past-of-tradi-728e7408adf1`
- RELATED_TO -> operation: `date-2018-04-activity-breach-of-german-chemicals-giant-bayer-nhttps-www-dw-com-en-b-152913d1b42b`
- RELATED_TO -> operation: `date-2018-11-activity-breach-of-swiss-drug-maker-roche-nhttps-www-reuters-com-artic-7a51bdf68bff`
- RELATED_TO -> operation: `date-2019-early-activity-covestro-is-regarded-as-germany-s-most-successful-spin-off-53fd5eb8329c`
- RELATED_TO -> operation: `date-2019-early-activity-another-manufacturer-of-adhesives-bostik-of-france-was-inf-db5167dc431c`
- RELATED_TO -> operation: `date-2019-activity-lion-air-marriott-and-valve-declined-to-comment-or-were-not-imme-4fa6bb8fa727`
- RELATED_TO -> operation: `date-2019-late-activity-breach-of-german-chemicals-company-lanxess-nhttps-www-tages-2a1e532515b4`
- RELATED_TO -> operation: `date-2020-02-activity-based-on-previous-knowledge-and-targeting-of-the-winnti-group-c63eea20458e`
- RELATED_TO -> operation: `date-2021-03-activity-exchange-servers-under-siege-from-at-least-10-apt-groups-nhtt-54ce92dbb559`
- TARGETS -> sector: `online-video-game-companies`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

