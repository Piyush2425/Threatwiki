# TA505, Graceful Spider, Gold Evergreen

## Aliases
- TA505
- Graceful Spider
- Gold Evergreen
- Gold Tahoe
- TEMP.Warlock
- ATK 103
- SectorJ04
- Hive0065
- Chimborazo
- Spandex Tempest
- G0092

## Description
(Proofpoint) Proofpoint researchers track a wide range of threat actors involved in both financially motivated cybercrime and state-sponsored actions. One of the more prolific actors that we track – referred to as TA505 – is responsible for the largest malicious spam campaigns we have ever observed, distributing instances of the Dridex banking Trojan, Locky ransomware, Jaff ransomware, The Trick banking Trojan, and several others in very high volumes.

Because TA505 is such a significant part of the email threat landscape, this blog provides a retrospective on the shifting malware, payloads, and campaigns associated with this actor. We examine their use malware such as Jaff, Bart, and Rockloader that appear to be exclusive to this group as well as more widely distributed malware like Dridex and Pony. Where possible, we detail the affiliate models with which they are involved and outline the current state of TA505 campaigns.

TA505 is arguably one of the most significant financially motivated threat actors because of the extraordinary volumes of messages they send. The variety of malware delivered by the group also demonstrates their deep connections to the underground malware scene. At the time of writing, Locky ransomware remains their malware of choice, even as the group continues to experiment with a variety of additional malware.

Much of the malware from TA505 has been observed to be distributed using {{Avalanche}}, Cutwail (operated by {{Narwhal Spider}}), Necurs (operated by {{Monty Spider}}) and Emotet (operated by {{Mummy Spider, TA542}}).

TA505 also has some infrastructure overlap with {{Buhtrap, Ratopak Spider}} and Group-IB found several relationships with {{Silence, Contract Crew}}.

The Dridex development appears to have been done by a subgroup named {{Indrik Spider}} and, by extension, {{Doppel Spider}}.

See also: {{Dungeon Spider}} and {{FIN11}}.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [FlawedAmmyy](../tools/flawedammyy.md) (used by 6 threat actors)
- [TinyMet](../tools/tinymet.md) (used by 4 threat actors)
- [Dridex](../tools/dridex.md) (used by 3 threat actors)
- [RMS](../tools/rms.md) (used by 3 threat actors)
- [Amadey](../tools/amadey.md) (used by 2 threat actors)
- [AndroMut](../tools/andromut.md) (used by 2 threat actors)
- [Get2](../tools/get2.md) (used by 2 threat actors)
- [Locky](../tools/locky.md) (used by 2 threat actors)
- [MINEBRIDGE](../tools/minebridge.md) (used by 2 threat actors)
- [Neutrino](../tools/neutrino.md) (used by 2 threat actors)
- [Pony](../tools/pony.md) (used by 2 threat actors)
- [Shifu](../tools/shifu.md) (used by 2 threat actors)
- [Snatch](../tools/snatch.md) (used by 2 threat actors)
- [Bart](../tools/bart.md) (used by 1 threat actors)
- [CryptoLocker](../tools/cryptolocker.md) (used by 1 threat actors)
- [CryptoMix](../tools/cryptomix.md) (used by 1 threat actors)
- [Dudear](../tools/dudear.md) (used by 1 threat actors)
- [EmailStealer](../tools/emailstealer.md) (used by 1 threat actors)
- [FlawedGrace](../tools/flawedgrace.md) (used by 1 threat actors)
- [FlowerPippi](../tools/flowerpippi.md) (used by 1 threat actors)
- [GameOver Zeus](../tools/gameover-zeus.md) (used by 1 threat actors)
- [Gelup](../tools/gelup.md) (used by 1 threat actors)
- [GlobeImposter](../tools/globeimposter.md) (used by 1 threat actors)
- [Jaff](../tools/jaff.md) (used by 1 threat actors)
- [Kegotip](../tools/kegotip.md) (used by 1 threat actors)
- [MirrorBlast](../tools/mirrorblast.md) (used by 1 threat actors)
- [Philadelphia](../tools/philadelphia.md) (used by 1 threat actors)
- [ReflectiveGnome](../tools/reflectivegnome.md) (used by 1 threat actors)
- [RockLoader](../tools/rockloader.md) (used by 1 threat actors)
- [SDBbot](../tools/sdbbot.md) (used by 1 threat actors)
- [ServHelper](../tools/servhelper.md) (used by 1 threat actors)
- [TeslaGun](../tools/teslagun.md) (used by 1 threat actors)
- [Zeus](../tools/zeus.md) (used by 1 threat actors)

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
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[FlawedAmmyy](../tools/flawedammyy.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Buhtrap, Ratopak Spider](../actors/buhtrap-ratopak-spider.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Cobalt Group](../actors/cobalt-group.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[TinyMet](../tools/tinymet.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [FIN11](../actors/fin11.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
- **[Dridex](../tools/dridex.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Indrik Spider](../actors/indrik-spider.md)
  - [TA530](../actors/ta530.md)
- **[RMS](../tools/rms.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Gamaredon Group](../actors/gamaredon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
- **[Amadey](../tools/amadey.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
- **[AndroMut](../tools/andromut.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
- **[Get2](../tools/get2.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
- **[Locky](../tools/locky.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Dungeon Spider](../actors/dungeon-spider.md)
- **[MINEBRIDGE](../tools/minebridge.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
- **[Neutrino](../tools/neutrino.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [OPERA1ER](../actors/opera1er.md)
- **[Pony](../tools/pony.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
- **[Shifu](../tools/shifu.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
- **[Snatch](../tools/snatch.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA554](../actors/ta554.md)
- **[Bart](../tools/bart.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CryptoLocker](../tools/cryptolocker.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CryptoMix](../tools/cryptomix.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Dudear](../tools/dudear.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EmailStealer](../tools/emailstealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FlawedGrace](../tools/flawedgrace.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- +14 more tools

## Related Groups
- None

## Operations
- {'date': '2017-10', 'activity': 'On October 10, TA505 introduced their first geo-targeted campaign dropping either Locky or The Trick banking Trojan. In this campaign, HTML files were attached to emails inquiring about the status of an invoice.\nhttps://www.proofpoint.com/us/threat-insight/post/ta505-shifts-times'}
- {'date': '2018-06', 'activity': 'We first observed an actor embedding SettingContent-ms inside a PDF on June 18. However, on July 16 we observed a particularly large campaign with hundreds of thousands of messages attempting to deliver PDF attachments with an embedded SettingContent-ms file.\nhttps://www.proofpoint.com/us/threat-insight/post/ta505-abusing-settingcontent-ms-within-pdf-files-distribute-flawedammyy-rat'}
- {'date': '2018-11', 'activity': 'Since November 15, 2018, Proofpoint began observing email campaigns from a specific actor targeting large retail chains, restaurant chains and grocery chains, as well as other organizations in the food and beverage industries.\nhttps://www.proofpoint.com/us/threat-insight/post/ta505-targets-us-retail-industry-personalized-attachments'}
- {'date': '2018-11', 'activity': 'ServHelper and FlawedGrace – New malware introduced by TA505\nhttps://www.proofpoint.com/us/threat-insight/post/servhelper-and-flawedgrace-new-malware-introduced-ta505'}
- {'date': '2018-12', 'activity': 'In mid-December 2018 a spear-phishing campaign was detected as targeting large US-based retailers along with organizations in the food and beverage industry. Masquerading as a legitimate communication sent from a Ricoh printer, the initial email lured victims into opening an attached malicious Microsoft Word document.'}
- {'date': '2018-12', 'activity': 'Last month, 360 Threat Intelligence Center captured multiple phishing emails sent by TA505 Group to target financial institutions. These phishing emails contain Excel attachments with Excel 4.0 Macro embedded and download Backdoor at last.\nhttps://ti.360.net/blog/articles/excel-4.0-macro-utilized-by-ta505-to-target-financial-institutions-recently-en/'}
- {'date': '2019-04', 'activity': 'LOLBins and a New Backdoor Malware\nhttps://www.cybereason.com/blog/threat-actor-ta505-targets-financial-enterprises-using-lolbins-and-a-new-backdoor-malware'}
- {'date': '2019-04', 'activity': 'While monitoring their activities, we found that the group is still updating their tactics, techniques, and procedures (TTPs). In April, TA505 targeted Latin American countries Chile and Mexico, and even Italy using either FlawedAmmyy RAT or RMS RAT as payload. By the end of April, we learned that the group started to go after targets in East Asian countries such as China, South Korea, and Taiwan using FlawedAmmyy RAT as its payload.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/shifting-tactics-breaking-down-ta505-groups-use-of-html-rats-and-other-techniques-in-latest-campaigns/'}
- {'date': '2019-05', 'activity': 'During the last month our Threat Intelligence surveillance team spotted increasing evidence of an operation intensification against the Banking sector.\nhttps://blog.yoroi.company/research/the-stealthy-email-stealer-in-the-ta505-arsenal/'}
- {'date': '2019-05', 'activity': 'In the last few days, during monitoring activities, Yoroi CERT noticed a suspicious attack against an Italian organization. The malicious email contains a highly suspicious sample which triggered the ZLAB team to investigate its capabilities and its possible attribution, discovering a potential expansion of the TA505 operation.\nhttps://blog.yoroi.company/research/ta505-is-expanding-its-operations/'}
- {'date': '2019-06', 'activity': 'In June 2019, TA505 appears to have introduced yet another new downloader malware, AndroMut, which has some similarities in code and behavior to Andromeda, a long-established malware family.\nhttps://www.proofpoint.com/us/threat-insight/post/ta505-begins-summer-campaigns-new-pet-malware-downloader-andromut-uae-south'}
- {'date': '2019-06', 'activity': 'Latest Spam Campaigns from TA505 Now Using New Malware Tools Gelup and FlowerPippi\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/latest-spam-campaigns-from-ta505-now-using-new-malware-tools-gelup-and-flowerpippi/'}
- {'date': '2019-08', 'activity': 'Given the group’s active campaigns since our updates in June and July, we continued following their latest campaigns. Just like in previous operations, they continue to make small changes, such as targeting other countries, entities, or the combination of techniques used for deployment, for each campaign.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/ta505-at-it-again-variety-is-the-spice-of-servhelper-and-flawedammyy/'}
- {'date': '2019-09', 'activity': 'In September 2019, Proofpoint researchers observed a prolific threat actor, TA505, sending email campaigns that attempt to deliver and install Get2, a new downloader. Get2 was, in turn, observed downloading FlawedGrace, FlawedAmmyy, Snatch, and SDBbot (a new RAT) as secondary payloads.\nhttps://www.proofpoint.com/us/threat-insight/post/ta505-distributes-new-sdbbot-remote-access-trojan-get2-downloader'}
- {'date': '2019-12', 'activity': 'Throughout January 2020, FireEye has continued to observe multiple targeted phishing campaigns designed to download and deploy a backdoor we track as MINEBRIDGE.\nhttps://www.fireeye.com/blog/threat-research/2020/01/stomp-2-dis-brilliance-in-the-visual-basics.html'}
- {'date': '2019', 'activity': "TA505 hacking crew spent much of 2019 trying to breach South Korea's financial sector\nhttps://www.cyberscoop.com/ta505-south-korea-bank-phishing/"}
- {'date': '2019', 'activity': "In this newly discovered campaign from TA505, threat actors targeted German companies with trojanized emails disguised as job applicants. While this activity appeared to be geographically based in Germany, these same techniques could easily be applied to any organization.\nOnce the email attachment was activated, a company's secure credentials and credit card data could be transmitted covertly to the threat actors. In the 2019 iterations of this attack, TA505 used commercial tools to encrypt all the users files, which suggests this recent activity could also lay the groundwork for an infection vector into the company's network to encrypt files.\nhttps://blog.prevailion.com/2020/03/the-curious-case-of-criminal-curriculum.html"}
- {'date': '2020-01', 'activity': 'Microsoft says that an ongoing TA505 phishing campaign is using attachments featuring HTML redirectors for delivering malicious Excel documents, this being the first time the threat actors have been seen adopting this technique.\nhttps://www.bleepingcomputer.com/news/security/microsoft-detects-new-ta505-malware-attacks-after-short-break/'}
- {'date': '2020-04', 'activity': 'TA505 Continues to Infect Networks With SDBbot RAT\nhttps://securityintelligence.com/posts/ta505-continues-to-infect-networks-with-sdbbot-rat/'}
- {'date': '2020-06', 'activity': 'To evade detection, hackers are requiring targets to complete CAPTCHAs\nhttps://arstechnica.com/information-technology/2020/06/to-evade-detection-hackers-are-requiring-targets-to-complete-captchas/'}
- {'date': '2020-10', 'activity': 'Microsoft is warning that cybercriminals have started to incorporate exploit code for the ZeroLogon vulnerability in their attacks.\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-now-using-critical-windows-flaw-in-attacks/'}
- {'date': '2021-06', 'activity': 'Signed MSI files, Raccoon and Amadey are used for installing ServHelper RAT\nhttps://blog.talosintelligence.com/2021/08/raccoon-and-amadey-install-servhelper.html'}
- {'date': '2021-09', 'activity': 'Explosive New MirrorBlast Campaign Targets Financial Companies\nhttps://blog.morphisec.com/explosive-new-mirrorblast-campaign-targets-financial-companies'}
- {'date': '2021-09', 'activity': 'Whatta TA: TA505 Ramps Up Activity, Delivers New FlawedGrace Variant\nhttps://www.proofpoint.com/us/blog/threat-insight/whatta-ta-ta505-ramps-activity-delivers-new-flawedgrace-variant'}
- {'date': '2021-10', 'activity': 'TA505 exploits SolarWinds Serv-U vulnerability (CVE-2021-35211) for initial access\nhttps://research.nccgroup.com/2021/11/08/ta505-exploits-solarwinds-serv-u-vulnerability-cve-2021-35211-for-initial-access/'}

## Countries
- Russia

## Sectors
- Education
- Financial
- Healthcare
- Hospitality
- Retail

## References
- https://www.proofpoint.com/us/threat-insight/post/threat-actor-profile-ta505-dridex-globeimposter
- https://www.secureworks.com/research/evolution-of-the-gold-evergreen-threat-group
- https://krebsonsecurity.com/2019/12/inside-evil-corp-a-100m-cybercrime-menace/
- https://e.cyberint.com/hubfs/Report%20Legit%20Remote%20Access%20Tools%20Turn%20Into%20Threat%20Actors%20Tools/CyberInt_Legit%20Remote%20Access%20Tools%20Turn%20Into%20Threat%20Actors’%20Tools_Report.pdf
- https://www.cybereason.com/blog/threat-actor-ta505-targets-financial-enterprises-using-lolbins-and-a-new-backdoor-malware
- https://threatpost.com/ta505-servhelper-malware/140792/
- https://blog.prevailion.com/2020/01/ta-505-global-ransomware-criminals.html
- https://public.intel471.com/blog/partners-in-crime-north-koreans-and-elite-russian-speaking-cybercriminals/
- https://blog.fox-it.com/2020/11/16/ta505-a-brief-history-of-their-time/
- https://blog.fox-it.com/2021/12/02/tracking-a-p2p-network-related-to-ta505/

## Graph Relationships
- USES -> tool: `amadey`
- USES -> tool: `andromut`
- USES -> tool: `bart`
- USES -> tool: `cryptolocker`
- USES -> tool: `cryptomix`
- USES -> tool: `dridex`
- USES -> tool: `dudear`
- USES -> tool: `emailstealer`
- USES -> tool: `flawedammyy`
- USES -> tool: `flawedgrace`
- USES -> tool: `flowerpippi`
- USES -> tool: `gameover-zeus`
- USES -> tool: `gelup`
- USES -> tool: `get2`
- USES -> tool: `globeimposter`
- USES -> tool: `jaff`
- USES -> tool: `kegotip`
- USES -> tool: `locky`
- USES -> tool: `minebridge`
- USES -> tool: `mirrorblast`
- USES -> tool: `neutrino`
- USES -> tool: `philadelphia`
- USES -> tool: `pony`
- USES -> tool: `reflectivegnome`
- USES -> tool: `rockloader`
- USES -> tool: `rms`
- USES -> tool: `sdbbot`
- USES -> tool: `servhelper`
- USES -> tool: `shifu`
- USES -> tool: `snatch`
- USES -> tool: `teslagun`
- USES -> tool: `tinymet`
- USES -> tool: `zeus`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2017-10-activity-on-october-10-ta505-introduced-their-first-geo-targeted-campa-ada4b989f4c2`
- RELATED_TO -> operation: `date-2018-06-activity-we-first-observed-an-actor-embedding-settingcontent-ms-inside-8aaacc81b3d2`
- RELATED_TO -> operation: `date-2018-11-activity-since-november-15-2018-proofpoint-began-observing-email-campa-289c47390b78`
- RELATED_TO -> operation: `date-2018-11-activity-servhelper-and-flawedgrace-new-malware-introduced-by-ta505-nh-ff8274b555f5`
- RELATED_TO -> operation: `date-2018-12-activity-in-mid-december-2018-a-spear-phishing-campaign-was-detected-a-b4077e4582dd`
- RELATED_TO -> operation: `date-2018-12-activity-last-month-360-threat-intelligence-center-captured-multiple-p-34904fa23e9f`
- RELATED_TO -> operation: `date-2019-04-activity-lolbins-and-a-new-backdoor-malware-nhttps-www-cybereason-com-b25a520ad874`
- RELATED_TO -> operation: `date-2019-04-activity-while-monitoring-their-activities-we-found-that-the-group-is-9b4916e139e6`
- RELATED_TO -> operation: `date-2019-05-activity-during-the-last-month-our-threat-intelligence-surveillance-te-c2f341a99212`
- RELATED_TO -> operation: `date-2019-05-activity-in-the-last-few-days-during-monitoring-activities-yoroi-cert-fe0011555714`
- RELATED_TO -> operation: `date-2019-06-activity-in-june-2019-ta505-appears-to-have-introduced-yet-another-new-6a0a3fd93e4a`
- RELATED_TO -> operation: `date-2019-06-activity-latest-spam-campaigns-from-ta505-now-using-new-malware-tools-bde6d4592e58`
- RELATED_TO -> operation: `date-2019-08-activity-given-the-group-s-active-campaigns-since-our-updates-in-june-fcf1b5bd05d6`
- RELATED_TO -> operation: `date-2019-09-activity-in-september-2019-proofpoint-researchers-observed-a-prolific-91eeaaf7aa34`
- RELATED_TO -> operation: `date-2019-12-activity-throughout-january-2020-fireeye-has-continued-to-observe-mult-be8654898714`
- RELATED_TO -> operation: `date-2019-activity-ta505-hacking-crew-spent-much-of-2019-trying-to-breach-south-kor-fe757dd52a36`
- RELATED_TO -> operation: `date-2019-activity-in-this-newly-discovered-campaign-from-ta505-threat-actors-targe-1bc1179b7174`
- RELATED_TO -> operation: `date-2020-01-activity-microsoft-says-that-an-ongoing-ta505-phishing-campaign-is-usi-e9429b1877ab`
- RELATED_TO -> operation: `date-2020-04-activity-ta505-continues-to-infect-networks-with-sdbbot-rat-nhttps-sec-12275622dd93`
- RELATED_TO -> operation: `date-2020-06-activity-to-evade-detection-hackers-are-requiring-targets-to-complete-3483afc44eab`
- RELATED_TO -> operation: `date-2020-10-activity-microsoft-is-warning-that-cybercriminals-have-started-to-inco-4e9082ce9da1`
- RELATED_TO -> operation: `date-2021-06-activity-signed-msi-files-raccoon-and-amadey-are-used-for-installing-s-7fd8d17cf5b2`
- RELATED_TO -> operation: `date-2021-09-activity-explosive-new-mirrorblast-campaign-targets-financial-companie-7c3e7ed9cf2d`
- RELATED_TO -> operation: `date-2021-09-activity-whatta-ta-ta505-ramps-up-activity-delivers-new-flawedgrace-va-2128c60b4772`
- RELATED_TO -> operation: `date-2021-10-activity-ta505-exploits-solarwinds-serv-u-vulnerability-cve-2021-35211-872775ea9e04`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `russia`

