# ALPHV, BlackCat Gang

## Aliases
- ALPHV
- ALPHVM
- BlackCat Gang
- UNC4466
- Ambitious Scorpius

## Description
(Palo Alto) BlackCat (aka ALPHV) is a ransomware family that surfaced in mid-November 2021 and quickly gained notoriety for its sophistication and innovation. Operating a ransomware-as-a-service (RaaS) business model, BlackCat was observed soliciting for affiliates in known cybercrime forums, offering to allow affiliates to leverage the ransomware and keep 80-90% of the ransom payment. The remainder would be paid to the BlackCat author.

The threat actors leveraging BlackCat, often referred to as the 'BlackCat gang,' utilize numerous tactics that are becoming increasingly commonplace in the ransomware space. Notably, they use multiple extortion techniques in some cases, including the siphoning of victim data before ransomware deployment, threats to release data if the ransom is not paid and distributed denial-of-service (DDoS) attacks.

Known affiliates are:
1. {{Subgroup: Scattered Spider}}

## Motivation
- Financial gain

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [GO Simple Tunnel](../tools/go-simple-tunnel.md) (used by 3 threat actors)
- [MEGAsync](../tools/megasync.md) (used by 3 threat actors)
- [Remcom](../tools/remcom.md) (used by 3 threat actors)
- [BlackCat](../tools/blackcat.md) (used by 2 threat actors)
- [WebBrowserPassView](../tools/webbrowserpassview.md) (used by 2 threat actors)
- [Munchkin](../tools/munchkin.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - +53 more groups
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - +22 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[GO Simple Tunnel](../tools/go-simple-tunnel.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Hydrochasma](../actors/hydrochasma.md)
- **[MEGAsync](../tools/megasync.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Indrik Spider](../actors/indrik-spider.md)
  - [Traveling Spider](../actors/traveling-spider.md)
- **[Remcom](../tools/remcom.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
- **[BlackCat](../tools/blackcat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN8](../actors/fin8.md)
- **[WebBrowserPassView](../tools/webbrowserpassview.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
- **[Munchkin](../tools/munchkin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-12', 'activity': 'Global IT services provider Inetum hit by ransomware attack\nhttps://www.bleepingcomputer.com/news/security/global-it-services-provider-inetum-hit-by-ransomware-attack/'}
- {'date': '2021-12', 'activity': 'Fashion giant Moncler confirms data breach after ransomware attack\nhttps://www.bleepingcomputer.com/news/security/fashion-giant-moncler-confirms-data-breach-after-ransomware-attack/'}
- {'date': '2022-01', 'activity': 'BlackCat ransomware implicated in attack on German oil companies\nhttps://www.zdnet.com/article/blackcat-ransomware-implicated-in-attack-on-german-oil-companies/'}
- {'date': '2022-01', 'activity': 'String of cyberattacks on European oil and chemical sectors likely not coordinated, officials say\nhttps://therecord.media/string-of-cyberattacks-on-european-oil-and-chemical-sectors-likely-not-coordinated-officials-say/'}
- {'date': '2022-02', 'activity': 'BlackCat (ALPHV) claims Swissport ransomware attack, leaks data\nhttps://www.bleepingcomputer.com/news/security/blackcat-alphv-claims-swissport-ransomware-attack-leaks-data/'}
- {'date': '2022-04', 'activity': 'BlackCat, believed a rebranded version of the BlackMatter or DarkSide ransomware group, has claimed to have successfully targeted several organizations including a popular Nigerian betting platform Bet9ja, three universities - FIU, NCAT State University, AIT-Thailand, and the largest natural gas supplier in Latin America - TGS, in the past few days.\nhttps://www.bankinfosecurity.com/blackcat-attack-on-betting-company-disrupts-service-a-18886'}
- {'date': '2022-05', 'activity': 'Austrian federal state Carinthia has been hit by the BlackCat ransomware gang, also known as ALPHV, who demanded a $5 million to unlock the encrypted computer systems.\nhttps://www.bleepingcomputer.com/news/security/blackcat-alphv-ransomware-asks-5-million-to-unlock-austrian-state/'}
- {'date': '2022-05', 'activity': 'Lockbit, Hive, and BlackCat attack automotive supplier in triple ransomware attack\nhttps://news.sophos.com/en-us/2022/08/10/lockbit-hive-and-blackcat-attack-automotive-supplier-in-triple-ransomware-attack/'}
- {'date': '2022-06', 'activity': 'Louisiana authorities investigating ransomware attack on city of Alexandria\nhttps://therecord.media/louisiana-authorities-investigating-ransomware-attack-on-city-of-alexandria/'}
- {'date': '2022-06', 'activity': 'BlackCat Attacks University of Pisa, Demands $4.5M Ransom\nhttps://www.bankinfosecurity.com/blackcat-attacks-university-pisa-demands-45m-ransom-a-19338'}
- {'date': '2022-06', 'activity': 'Ransomware gang creates site for employees to search for their stolen data\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-creates-site-for-employees-to-search-for-their-stolen-data/'}
- {'date': '2022-07', 'activity': 'BlackCat (aka ALPHV) Ransomware is Increasing Stakes up to $2,5M in Demands\nhttps://resecurity.com/blog/article/blackcat-aka-alphv-ransomware-is-increasing-stakes-up-to-25m-in-demands'}
- {'date': '2022-07', 'activity': 'Bandai Namco confirms hack after ALPHV ransomware data leak threat\nhttps://www.bleepingcomputer.com/news/security/bandai-namco-confirms-hack-after-alphv-ransomware-data-leak-threat/'}
- {'date': '2022-07', 'activity': 'The ALPHV ransomware gang, aka BlackCat, claimed responsibility for a cyberattack against Creos Luxembourg S.A. last week, a natural gas pipeline and electricity network operator in the central European country.\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-claims-attack-on-european-gas-pipeline/'}
- {'date': '2022-08', 'activity': 'Major airline technology provider Accelya attacked by ransomware group\nhttps://therecord.media/major-airline-technology-provider-accelya-attacked-by-ransomware-group/'}
- {'date': '2022-08', 'activity': "The BlackCat/ALPHV ransomware gang claimed responsibility for an attack that hit the systems of Italy's energy agency Gestore dei Servizi Energetici SpA (GSE) over the weekend.\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-claims-attack-on-italian-energy-agency/"}
- {'date': '2022-09', 'activity': '“BlackCat” attempts to up the pressure on Suffolk County; starts to leak data?\nhttps://www.databreaches.net/blackcat-attempts-to-up-the-pressure-on-suffolk-county-starts-to-leak-data/'}
- {'date': '2022-09', 'activity': 'BlackCat said they breached US Department of Defense contractor and went offline\nhttps://cybernews.com/news/blackcat-breached-department-of-defense-contractor-went-offline/'}
- {'date': '2022-10', 'activity': 'ALPHV Ransomware Affiliate Targets Vulnerable Backup Installations to Gain Initial Access\nhttps://www.mandiant.com/resources/blog/alphv-ransomware-backup'}
- {'date': '2022-12', 'activity': 'Colombian energy supplier EPM hit by BlackCat ransomware attack\nhttps://www.bleepingcomputer.com/news/security/colombian-energy-supplier-epm-hit-by-blackcat-ransomware-attack/'}
- {'date': '2022-12', 'activity': 'Toy maker Jakks Pacific reports cyberattack after multiple ransomware groups leak data\nhttps://therecord.media/toy-maker-jakks-pacific-reports-cyberattack-after-multiple-ransomware-groups-post-stolen-data/'}
- {'date': '2022-12', 'activity': 'Ransomware gang cloned victim’s website to leak stolen data\nhttps://www.bleepingcomputer.com/news/security/ransomware-gang-cloned-victim-s-website-to-leak-stolen-data/'}
- {'date': '2023-01', 'activity': 'The BlackCat Ransomware group claims to have hacked SOLAR INDUSTRIES INDIA and to have stolen 2TB of “secret military data.”\nhttps://securityaffairs.com/141409/data-breach/blackcat-ransomware-solar-industries-india.html'}
- {'date': '2023-01', 'activity': 'BlackCat Adds Indian Missile Fuel Maker to Its Victims List\nhttps://www.bankinfosecurity.com/blackcat-adds-indian-missile-fuel-maker-to-its-victims-list-a-21089'}
- {'date': '2023-02', 'activity': 'Pennsylvania Health System CEO Confirms BlackCat Attack\nhttps://www.bankinfosecurity.com/pennsylvania-health-system-ceo-confirms-blackcat-attack-a-21279'}
- {'date': '2023-02', 'activity': 'Ransomware gang posts breast cancer patients’ clinical photographs\nhttps://therecord.media/ransomware-lehigh-valley-alphv-black-cat'}
- {'date': '2023-02', 'activity': 'Reddit hackers threaten to leak data stolen in February breach\nhttps://www.bleepingcomputer.com/news/security/reddit-hackers-threaten-to-leak-data-stolen-in-february-breach/'}
- {'date': '2023-03', 'activity': 'Amazon-owned Ring denies ‘ransomware event’ following darknet listing\nhttps://therecord.media/ring-denies-ransomware-attack-alphv'}
- {'date': '2023-03', 'activity': 'Indian pharmaceutical giant warns of revenue loss, litigation after ransomware attack\nhttps://therecord.media/sun-pharma-india-ransomware-attack'}
- {'date': '2023-04', 'activity': 'Australian Law Firm Hack Affected 65 Government Agencies\nhttps://www.bankinfosecurity.com/australian-law-firm-hack-affected-65-government-agencies-a-23110'}
- {'date': '2023-05', 'activity': 'ALPHV gang claims ransomware attack on Constellation Software\nhttps://www.bleepingcomputer.com/news/security/alphv-gang-claims-ransomware-attack-on-constellation-software/'}
- {'date': '2023-05', 'activity': 'Legal services platform used by SEC, Pentagon investigating ransomware attack claims\nhttps://therecord.media/casepoint-legal-tech-platform-investigating-ransomware-attack-claims-blackcat'}
- {'date': '2023-05', 'activity': 'Norton Healthcare discloses data breach after May ransomware attack\nhttps://www.bleepingcomputer.com/news/security/norton-healthcare-discloses-data-breach-after-may-ransomware-attack/'}
- {'date': '2023-06', 'activity': 'BlackCat ransomware fails to extort Australian commercial law giant\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-fails-to-extort-australian-commercial-law-giant/'}
- {'date': '2023-06', 'activity': 'Now BlackCat extortionists threaten to leak stolen plastic surgery pics\nhttps://www.theregister.com/2023/06/22/blackcat_ransomware_plastic_surgery_clinic/'}
- {'date': '2023-06', 'activity': 'Bangladesh government website leaks citizens’ personal data\nhttps://techcrunch.com/2023/07/07/bangladesh-government-website-leaks-citizens-personal-data/>\nhttps://www.databreaches.net/almost-everything-you-have-posted-in-your-news-article-about-this-incident-is-a-total-crap-blackcat-to-bangladeshi-news-outlets/'}
- {'date': '2023-06', 'activity': 'AlphV group takes credit for ransomware attack on Georgia county\nhttps://therecord.media/forsyth-county-georgia-ransomware-alphv-post'}
- {'date': '2023-07', 'activity': 'BlackCat, Clop claim ransomware attack on cosmetics maker Estée Lauder\nhttps://therecord.media/blackcat-clop-claim-cyberattack-on-estee-lauder'}
- {'date': '2023-07', 'activity': 'ALPHV ransomware adds data leak API in new extortion strategy\nhttps://www.bleepingcomputer.com/news/security/alphv-ransomware-adds-data-leak-api-in-new-extortion-strategy/'}
- {'date': '2023-07', 'activity': 'Japanese watchmaker Seiko breached by BlackCat ransomware gang\nhttps://www.bleepingcomputer.com/news/security/japanese-watchmaker-seiko-breached-by-blackcat-ransomware-gang/'}
- {'date': '2023-08', 'activity': "Microsoft: BlackCat's Sphynx ransomware embeds Impacket, RemCom\nhttps://www.bleepingcomputer.com/news/microsoft/microsoft-blackcats-sphynx-ransomware-embeds-impacket-remcom/"}
- {'date': '2023-09', 'activity': 'BlackCat ransomware hits Azure Storage with Sphynx encryptor\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-hits-azure-storage-with-sphynx-encryptor/'}
- {'date': '2023-09', 'activity': 'Alphv group claims the hack of Clarion, a global manufacturer of audio and video equipment for cars\nhttps://securityaffairs.com/151299/data-breach/alphv-ransomware-hacked-clarion.html'}
- {'date': '2023-09', 'activity': 'Product leasing giant warns that sensitive information was stolen during cyberattack\nhttps://therecord.media/product-leasing-giant-progressive-ransomware'}
- {'date': '2023-09', 'activity': 'Large Michigan healthcare provider confirms ransomware attack\nhttps://therecord.media/mclaren-healthcare-ransomware-attack-michigan'}
- {'date': '2023-09', 'activity': 'Motel One discloses data breach following ransomware attack\nhttps://www.bleepingcomputer.com/news/security/motel-one-discloses-data-breach-following-ransomware-attack/'}
- {'date': '2023-10', 'activity': 'McLaren Health Care says data breach impacted 2.2 million people\nhttps://www.bleepingcomputer.com/news/security/mclaren-health-care-says-data-breach-impacted-22-million-people/'}
- {'date': '2023-10', 'activity': 'ALPHV ransomware gang claims attack on Florida circuit court\nhttps://www.bleepingcomputer.com/news/security/alphv-ransomware-gang-claims-attack-on-florida-circuit-court/'}
- {'date': '2023-10', 'activity': 'The Alphv ransomware gang stole 5TB of data from the Morrison Community Hospital\nhttps://securityaffairs.com/152486/cyber-crime/alphv-ransomware-morrison-community-hospital.html'}
- {'date': '2023-10', 'activity': 'BlackCat Climbs the Summit With a New Tactic\nhttps://unit42.paloaltonetworks.com/blackcat-ransomware-releases-new-utility-munchkin/'}
- {'date': '2023-10', 'activity': 'Another small firm suffers a serious ransomware attack: Cadre Services gets mauled by AlphV\nhttps://www.databreaches.net/another-small-firm-suffers-a-serious-ransomware-attack-cadre-services-gets-mauled-by-alphv/'}
- {'date': '2023-10', 'activity': 'BlackCat ransomware claims breach of healthcare giant Henry Schein\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-claims-breach-of-healthcare-giant-henry-schein/'}
- {'date': '2023-10', 'activity': 'Advarra hacked, threat actors threatening to leak data\nhttps://www.databreaches.net/exclusive-advarra-hacked-threat-actors-threatening-to-leak-data/'}
- {'date': '2023-11', 'activity': 'AlphV files an SEC complaint against MeridianLink for not disclosing a breach to the SEC\nhttps://www.databreaches.net/alphv-files-an-sec-complaint-against-meridianlink-for-not-disclosing-a-breach-to-the-sec/'}
- {'date': '2023-11', 'activity': 'Notorious ransomware gang takes credit for cyberattack on Fidelity National Financial\nhttps://therecord.media/fidelity-national-financial-ransomware-alphv-black-cat'}
- {'date': '2023-11', 'activity': 'The big bad BlackCat tries to bully Hampton-Newport News CSB. Shame on BlackCat.\nhttps://www.databreaches.net/the-big-bad-blackcat-tries-to-bully-hampton-newport-news-csb-shame-on-blackcat/'}
- {'date': '2023-11', 'activity': 'Henry Schein re-encrypted by BlackCat again\nhttps://www.databreaches.net/henry-schein-re-encrypted-by-blackcat-again/'}
- {'date': '2023-11', 'activity': 'HTC Global Services confirms cyberattack after data leaked online\nhttps://www.bleepingcomputer.com/news/security/htc-global-services-confirms-cyberattack-after-data-leaked-online/'}
- {'date': '2023-11', 'activity': 'Trans-Northern Pipelines investigating ALPHV ransomware attack claims\nhttps://www.bleepingcomputer.com/news/security/trans-northern-pipelines-investigating-alphv-ransomware-attack-claims/'}
- {'date': '2023-12', 'activity': 'AlphV claims an attack before even alerting the victim. How will that work out for them?\nhttps://www.databreaches.net/alphv-claims-an-attack-before-even-alerting-the-victim-how-will-that-work-out-for-them/'}
- {'date': '2023-12', 'activity': 'If at first you don’t succeed, screw it up again?\nhttps://www.databreaches.net/if-at-first-you-dont-succeed-screw-it-up-again/'}
- {'date': '2023-12', 'activity': 'AlphV reacts to law enforcement action by allowing affiliates to attack hospitals, critical infrastructure\nhttps://www.databreaches.net/alphv-reacts-to-law-enforcement-action-by-allowing-affiliates-to-attack-hospitals-critical-infrastructure/'}
- {'date': '2024-01', 'activity': 'ALPHV ransomware claims loanDepot, Prudential Financial breaches\nhttps://www.bleepingcomputer.com/news/security/alphv-ransomware-claims-loandepot-prudential-financial-breaches/'}
- {'date': '2024-02', 'activity': 'UnitedHealth subsidiary Optum hack linked to BlackCat ransomware\nhttps://www.bleepingcomputer.com/news/security/unitedhealth-subsidiary-optum-hack-linked-to-blackcat-ransomware/'}
- {'date': '2024-02', 'activity': 'Hessen Consumer Center says systems encrypted by ransomware\nhttps://www.bleepingcomputer.com/news/security/hessen-consumer-center-says-systems-encrypted-by-ransomware/'}
- {'date': '2024-03', 'activity': "BlackCat ransomware shuts down in exit scam, blames the 'feds'\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-shuts-down-in-exit-scam-blames-the-feds/\nhttps://www.bleepingcomputer.com/news/security/blackcat-ransomware-turns-off-servers-amid-claim-they-stole-22-million-ransom/"}

## Countries
- [Unknown]

## Sectors
- None

## References
- https://unit42.paloaltonetworks.com/blackcat-ransomware/
- https://krebsonsecurity.com/2022/01/who-wrote-the-alphv-blackcat-ransomware-strain/
- https://therecord.media/an-alphv-blackcat-representative-discusses-the-groups-plans-for-a-ransomware-meta-universe/
- https://www.darkreading.com/vulnerabilities-threats/everything-you-need-to-know-about-blackcat-alphav-
- https://securityintelligence.com/posts/blackcat-ransomware-levels-up-stealth-speed-exfiltration/
- https://www.trendmicro.com/en_us/research/23/f/malvertising-used-as-entry-vector-for-blackcat-actors-also-lever.html
- https://www.esentire.com/blog/the-notorious-alphv-blackcat-ransomware-gang-is-attacking-corporations-and-public-entities-using-google-ads-laced-with-malware-warns-esentire
- https://www.bleepingcomputer.com/news/security/fbi-alphv-ransomware-raked-in-300-million-from-over-1-000-victims/
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-353a
- https://www.sygnia.co/blog/blackcat-ransomware/
- https://www.menlosecurity.com/blog/swindled-blackcat-affiliate-wants-money-from-change-healthcare-ransom

## Graph Relationships
- USES -> tool: `blackcat`
- USES -> tool: `go-simple-tunnel`
- USES -> tool: `impacket`
- USES -> tool: `lazagne`
- USES -> tool: `megasync`
- USES -> tool: `mimikatz`
- USES -> tool: `munchkin`
- USES -> tool: `psexec`
- USES -> tool: `remcom`
- USES -> tool: `webbrowserpassview`
- RELATED_TO -> operation: `date-2021-12-activity-global-it-services-provider-inetum-hit-by-ransomware-attack-n-763081da1061`
- RELATED_TO -> operation: `date-2021-12-activity-fashion-giant-moncler-confirms-data-breach-after-ransomware-a-5ba00e1dfd3e`
- RELATED_TO -> operation: `date-2022-01-activity-blackcat-ransomware-implicated-in-attack-on-german-oil-compan-a1af9a5af465`
- RELATED_TO -> operation: `date-2022-01-activity-string-of-cyberattacks-on-european-oil-and-chemical-sectors-l-5d3b1a508b76`
- RELATED_TO -> operation: `date-2022-02-activity-blackcat-alphv-claims-swissport-ransomware-attack-leaks-data-e43e376347d7`
- RELATED_TO -> operation: `date-2022-04-activity-blackcat-believed-a-rebranded-version-of-the-blackmatter-or-d-7718dc093a93`
- RELATED_TO -> operation: `date-2022-05-activity-austrian-federal-state-carinthia-has-been-hit-by-the-blackcat-65b6efb42c56`
- RELATED_TO -> operation: `date-2022-05-activity-lockbit-hive-and-blackcat-attack-automotive-supplier-in-tripl-31e3ea5e452d`
- RELATED_TO -> operation: `date-2022-06-activity-louisiana-authorities-investigating-ransomware-attack-on-city-6eb962a883f0`
- RELATED_TO -> operation: `date-2022-06-activity-blackcat-attacks-university-of-pisa-demands-4-5m-ransom-nhttp-062b38f1178a`
- RELATED_TO -> operation: `date-2022-06-activity-ransomware-gang-creates-site-for-employees-to-search-for-thei-e7a98fd5e8e8`
- RELATED_TO -> operation: `date-2022-07-activity-blackcat-aka-alphv-ransomware-is-increasing-stakes-up-to-2-5m-9efbadbff887`
- RELATED_TO -> operation: `date-2022-07-activity-bandai-namco-confirms-hack-after-alphv-ransomware-data-leak-t-f8a9e66b38da`
- RELATED_TO -> operation: `date-2022-07-activity-the-alphv-ransomware-gang-aka-blackcat-claimed-responsibility-2f203679b77c`
- RELATED_TO -> operation: `date-2022-08-activity-major-airline-technology-provider-accelya-attacked-by-ransomw-f9222d6ce590`
- RELATED_TO -> operation: `date-2022-08-activity-the-blackcat-alphv-ransomware-gang-claimed-responsibility-for-f56fb1062d88`
- RELATED_TO -> operation: `date-2022-09-activity-blackcat-attempts-to-up-the-pressure-on-suffolk-county-starts-003ca7d304f5`
- RELATED_TO -> operation: `date-2022-09-activity-blackcat-said-they-breached-us-department-of-defense-contract-f84eb9a1f38f`
- RELATED_TO -> operation: `date-2022-10-activity-alphv-ransomware-affiliate-targets-vulnerable-backup-installa-8fba81d11cb3`
- RELATED_TO -> operation: `date-2022-12-activity-colombian-energy-supplier-epm-hit-by-blackcat-ransomware-atta-4faef647b493`
- RELATED_TO -> operation: `date-2022-12-activity-toy-maker-jakks-pacific-reports-cyberattack-after-multiple-ra-d27fd00b234f`
- RELATED_TO -> operation: `date-2022-12-activity-ransomware-gang-cloned-victim-s-website-to-leak-stolen-data-n-77b3246c7717`
- RELATED_TO -> operation: `date-2023-01-activity-the-blackcat-ransomware-group-claims-to-have-hacked-solar-ind-517b35db991b`
- RELATED_TO -> operation: `date-2023-01-activity-blackcat-adds-indian-missile-fuel-maker-to-its-victims-list-n-f5f117616d4f`
- RELATED_TO -> operation: `date-2023-02-activity-pennsylvania-health-system-ceo-confirms-blackcat-attack-nhttp-22411bb25501`
- RELATED_TO -> operation: `date-2023-02-activity-ransomware-gang-posts-breast-cancer-patients-clinical-photogr-790fa59750ab`
- RELATED_TO -> operation: `date-2023-02-activity-reddit-hackers-threaten-to-leak-data-stolen-in-february-breac-d19d573c6b0a`
- RELATED_TO -> operation: `date-2023-03-activity-amazon-owned-ring-denies-ransomware-event-following-darknet-l-53e8855722c4`
- RELATED_TO -> operation: `date-2023-03-activity-indian-pharmaceutical-giant-warns-of-revenue-loss-litigation-d6324376b55d`
- RELATED_TO -> operation: `date-2023-04-activity-australian-law-firm-hack-affected-65-government-agencies-nhtt-c20c27301bc6`
- RELATED_TO -> operation: `date-2023-05-activity-alphv-gang-claims-ransomware-attack-on-constellation-software-8f46970e15a9`
- RELATED_TO -> operation: `date-2023-05-activity-legal-services-platform-used-by-sec-pentagon-investigating-ra-8e6281425593`
- RELATED_TO -> operation: `date-2023-05-activity-norton-healthcare-discloses-data-breach-after-may-ransomware-1af651671435`
- RELATED_TO -> operation: `date-2023-06-activity-blackcat-ransomware-fails-to-extort-australian-commercial-law-4655d7ac6eaf`
- RELATED_TO -> operation: `date-2023-06-activity-now-blackcat-extortionists-threaten-to-leak-stolen-plastic-su-8c28ce7ad94f`
- RELATED_TO -> operation: `date-2023-06-activity-bangladesh-government-website-leaks-citizens-personal-data-nh-53e96f1d486f`
- RELATED_TO -> operation: `date-2023-06-activity-alphv-group-takes-credit-for-ransomware-attack-on-georgia-cou-8c2dc82e1e7d`
- RELATED_TO -> operation: `date-2023-07-activity-blackcat-clop-claim-ransomware-attack-on-cosmetics-maker-est-321d404bfe05`
- RELATED_TO -> operation: `date-2023-07-activity-alphv-ransomware-adds-data-leak-api-in-new-extortion-strategy-99aeb450b53c`
- RELATED_TO -> operation: `date-2023-07-activity-japanese-watchmaker-seiko-breached-by-blackcat-ransomware-gan-1776ad8268b3`
- RELATED_TO -> operation: `date-2023-08-activity-microsoft-blackcat-s-sphynx-ransomware-embeds-impacket-remcom-f224f31b4d7b`
- RELATED_TO -> operation: `date-2023-09-activity-blackcat-ransomware-hits-azure-storage-with-sphynx-encryptor-c30eb48402a5`
- RELATED_TO -> operation: `date-2023-09-activity-alphv-group-claims-the-hack-of-clarion-a-global-manufacturer-c09d80c25c77`
- RELATED_TO -> operation: `date-2023-09-activity-product-leasing-giant-warns-that-sensitive-information-was-st-b92c8c797aa7`
- RELATED_TO -> operation: `date-2023-09-activity-large-michigan-healthcare-provider-confirms-ransomware-attack-6f99dee2a37f`
- RELATED_TO -> operation: `date-2023-09-activity-motel-one-discloses-data-breach-following-ransomware-attack-n-d5c04daccf15`
- RELATED_TO -> operation: `date-2023-10-activity-mclaren-health-care-says-data-breach-impacted-2-2-million-peo-4a983054c680`
- RELATED_TO -> operation: `date-2023-10-activity-alphv-ransomware-gang-claims-attack-on-florida-circuit-court-d7d7271b9329`
- RELATED_TO -> operation: `date-2023-10-activity-the-alphv-ransomware-gang-stole-5tb-of-data-from-the-morrison-9fe94a842b46`
- RELATED_TO -> operation: `date-2023-10-activity-blackcat-climbs-the-summit-with-a-new-tactic-nhttps-unit42-pa-ec9a542d52ef`
- RELATED_TO -> operation: `date-2023-10-activity-another-small-firm-suffers-a-serious-ransomware-attack-cadre-9472475f90cc`
- RELATED_TO -> operation: `date-2023-10-activity-blackcat-ransomware-claims-breach-of-healthcare-giant-henry-s-c1a67cc59737`
- RELATED_TO -> operation: `date-2023-10-activity-advarra-hacked-threat-actors-threatening-to-leak-data-nhttps-d769176b5dee`
- RELATED_TO -> operation: `date-2023-11-activity-alphv-files-an-sec-complaint-against-meridianlink-for-not-dis-9b0e8d8d7f1b`
- RELATED_TO -> operation: `date-2023-11-activity-notorious-ransomware-gang-takes-credit-for-cyberattack-on-fid-255840a87922`
- RELATED_TO -> operation: `date-2023-11-activity-the-big-bad-blackcat-tries-to-bully-hampton-newport-news-csb-5a9c21586e87`
- RELATED_TO -> operation: `date-2023-11-activity-henry-schein-re-encrypted-by-blackcat-again-nhttps-www-databr-aa05ff9de8fb`
- RELATED_TO -> operation: `date-2023-11-activity-htc-global-services-confirms-cyberattack-after-data-leaked-on-73d50e03894c`
- RELATED_TO -> operation: `date-2023-11-activity-trans-northern-pipelines-investigating-alphv-ransomware-attac-62c3a299988a`
- RELATED_TO -> operation: `date-2023-12-activity-alphv-claims-an-attack-before-even-alerting-the-victim-how-wi-4e4f75490b4e`
- RELATED_TO -> operation: `date-2023-12-activity-if-at-first-you-don-t-succeed-screw-it-up-again-nhttps-www-da-c4c15fe8964b`
- RELATED_TO -> operation: `date-2023-12-activity-alphv-reacts-to-law-enforcement-action-by-allowing-affiliates-0fa455b4331c`
- RELATED_TO -> operation: `date-2024-01-activity-alphv-ransomware-claims-loandepot-prudential-financial-breach-06efdd5e7890`
- RELATED_TO -> operation: `date-2024-02-activity-unitedhealth-subsidiary-optum-hack-linked-to-blackcat-ransomw-52ad35a8580d`
- RELATED_TO -> operation: `date-2024-02-activity-hessen-consumer-center-says-systems-encrypted-by-ransomware-n-af4cac3d37b7`
- RELATED_TO -> operation: `date-2024-03-activity-blackcat-ransomware-shuts-down-in-exit-scam-blames-the-feds-n-b84720ced37f`
- OPERATES_IN -> country: `unknown`

