# MuddyWater, Seedworm, TEMP.Zagros, Static Kitten

## Aliases
- MuddyWater
- Seedworm
- TEMP.Zagros
- Static Kitten
- Mercury
- TA450
- Cobalt Ulster
- ATK 51
- T-APT-14
- ITG17
- Mango Sandstorm
- Boggy Serpens
- Yellow Nix
- G0069

## Description
(Reaqta) MuddyWater is an APT group that has been active throughout 2017, targeting victims in Middle East with in-memory vectors leveraging on Powershell, in a family of attacks now identified as “Living off the land”, as they don’t require the creation of new binaries on the victim’s machine, thus maintaining a low detection profile and a low forensic footprint.

The operators behind MuddyWater are likely espionage motivated, we derive this information from the analysis of data and backdoors behaviors. We also find that despite the strong preponderance of victims from Pakistan, the most active targets appear to be in: Saudi Arabia, UAE and Iraq. Amongst the victims we identify a variety of entities with a stronger focus at Governments, Telcos and Oil companies.

By tracking the operations we finally figure out that the originating country is likely to be Iran, while it remains harder to ascertain whether MuddyWater is state sponsored or a criminal organization incline to espionage.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [PowerSploit](../tools/powersploit.md) (used by 11 threat actors)
- [EmpireProject](../tools/empireproject.md) (used by 10 threat actors)
- [Meterpreter](../tools/meterpreter.md) (used by 10 threat actors)
- [CrackMapExec](../tools/crackmapexec.md) (used by 3 threat actors)
- [Koadic](../tools/koadic.md) (used by 3 threat actors)
- [ChromeCookiesView](../tools/chromecookiesview.md) (used by 2 threat actors)
- [QUADAGENT](../tools/quadagent.md) (used by 2 threat actors)
- [BugSleep](../tools/bugsleep.md) (used by 1 threat actors)
- [chrome-passwords](../tools/chrome-passwords.md) (used by 1 threat actors)
- [CLOUDSTATS](../tools/cloudstats.md) (used by 1 threat actors)
- [DCHSpy](../tools/dchspy.md) (used by 1 threat actors)
- [DELPHSTATS](../tools/delphstats.md) (used by 1 threat actors)
- [FruityC2](../tools/fruityc2.md) (used by 1 threat actors)
- [MuddyC2Go](../tools/muddyc2go.md) (used by 1 threat actors)
- [Mudwater](../tools/mudwater.md) (used by 1 threat actors)
- [MZCookiesView](../tools/mzcookiesview.md) (used by 1 threat actors)
- [PhonyC2](../tools/phonyc2.md) (used by 1 threat actors)
- [Powermud](../tools/powermud.md) (used by 1 threat actors)
- [POWERSTATS](../tools/powerstats.md) (used by 1 threat actors)
- [PowGoop](../tools/powgoop.md) (used by 1 threat actors)
- [PRB-Backdoor](../tools/prb-backdoor.md) (used by 1 threat actors)
- [Secure Socket Funneling](../tools/secure-socket-funneling.md) (used by 1 threat actors)
- [SHARPSTATS](../tools/sharpstats.md) (used by 1 threat actors)
- [Shootback](../tools/shootback.md) (used by 1 threat actors)
- [Smbmap](../tools/smbmap.md) (used by 1 threat actors)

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
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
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
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - +6 more groups
- **[PowerSploit](../tools/powersploit.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dark Pink](../actors/dark-pink.md)
  - [FIN13](../actors/fin13.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [PowerPool](../actors/powerpool.md)
  - +2 more groups
- **[EmpireProject](../tools/empireproject.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CopyKittens, Slayer Kitten](../actors/copykittens-slayer-kitten.md)
  - [FIN10](../actors/fin10.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [LockBit Gang](../actors/lockbit-gang.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[Meterpreter](../tools/meterpreter.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [FIN7](../actors/fin7.md)
  - [GCMAN](../actors/gcman.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [Tomiris](../actors/tomiris.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[CrackMapExec](../tools/crackmapexec.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LockBit Gang](../actors/lockbit-gang.md)
- **[Koadic](../tools/koadic.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [LazyScripter](../actors/lazyscripter.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
- **[ChromeCookiesView](../tools/chromecookiesview.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
- **[QUADAGENT](../tools/quadagent.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- **[BugSleep](../tools/bugsleep.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[chrome-passwords](../tools/chrome-passwords.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CLOUDSTATS](../tools/cloudstats.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DCHSpy](../tools/dchspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DELPHSTATS](../tools/delphstats.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FruityC2](../tools/fruityc2.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MuddyC2Go](../tools/muddyc2go.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Mudwater](../tools/mudwater.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MZCookiesView](../tools/mzcookiesview.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- +9 more tools

## Related Groups
- None

## Operations
- {'date': '2017-02', 'activity': 'The MuddyWater attacks are primarily against Middle Eastern nations. However, we have also observed attacks against surrounding nations and beyond, including targets in India and the USA.\nhttps://unit42.paloaltonetworks.com/unit42-muddying-the-water-targeted-attacks-in-the-middle-east/'}
- {'date': '2018-01', 'activity': 'Updated Tactics, Techniques and Procedures in Spear Phishing Campaign\nWe attribute this activity to TEMP.Zagros (reported by Palo Alto Networks and Trend Micro as MuddyWater), an Iran-nexus actor that has been active since at least May 2017. This actor has engaged in prolific spear phishing of government and defense entities in Central and Southwest Asia.\nhttps://www.fireeye.com/blog/threat-research/2018/03/iranian-threat-group-updates-ttps-in-spear-phishing-campaign.html'}
- {'date': '2018-03', 'activity': 'Campaign Possibly Connected to “MuddyWater” Surfaces in the Middle East and Central Asia\nWe discovered a new campaign targeting organizations in Turkey, Pakistan and Tajikistan that has some similarities with an earlier campaign named MuddyWater, which hit various industries in several countries, primarily in the Middle East and Central Asia.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/campaign-possibly-connected-muddywater-surfaces-middle-east-central-asia/'}
- {'date': '2018-05', 'activity': 'Another Potential MuddyWater Campaign uses Powershell-based PRB-Backdoor\nIn May 2018, we found a new sample (Detected as W2KM_DLOADR.UHAOEEN) that may be related to this campaign. Like the previous campaigns, these samples again involve a Microsoft Word document embedded with a malicious macro that is capable of executing PowerShell (PS) scripts leading to a backdoor payload. One notable difference in the analyzed samples is that they do not directly download the Visual Basic Script(VBS) and PowerShell component files, and instead encode all the scripts on the document itself. The scripts will then be decoded and dropped to execute the payload without needing to download the component files.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/another-potential-muddywater-campaign-uses-powershell-based-prb-backdoor/'}
- {'date': '2018-05', 'activity': 'We recently noticed a large amount of spear phishing documents that appear to be targeting government bodies, military entities, telcos and educational institutions in Jordan, Turkey, Azerbaijan and Pakistan, in addition to the continuous targeting of Iraq and Saudi Arabia, other victims were also detected in Mali, Austria, Russia, Iran and Bahrain.. These new documents have appeared throughout 2018 and escalated from May onwards. The attacks are still ongoing.\nhttps://securelist.com/muddywater/88059/'}
- {'date': '2018-09', 'activity': 'Group remains highly active with more than 130 victims in 30 organizations hit since September 2018.\nSeedworm’s motivations are much like many cyber espionage groups that we observe—they seek to acquire actionable information about the targeted organizations and individuals. They accomplish this with a preference for speed and agility over operational security, which ultimately led to our identification of their key operational infrastructure.\nhttps://www.symantec.com/blogs/threat-intelligence/seedworm-espionage-group'}
- {'date': '2018-11', 'activity': 'Operations in Lebanon and Oman\nMuddyWater has recently been targeting victims likely from Lebanon and Oman, while leveraging compromised domains, one of which is owned by an Israeli web developer. The investigation aimed to uncover additional details regarding the compromise vector. Further, we wished to determine the infection vector, which is currently unknown. With that in mind, past experience implies that this might be a two-stage spear-phishing campaign.\nhttps://www.clearskysec.com/wp-content/uploads/2018/11/MuddyWater-Operations-in-Lebanon-and-Oman.pdf'}
- {'date': '2019-04', 'activity': 'Targeting Kurdish Political Groups and Organizations in Turkey\nHowever, unlike the previous vector, we did not identify this time any compromised servers used to host the malware’s code. Instead, the lure document already contains the malicious code. We also detected five additional files that operate in a similar file to the aforementioned document; but unlike that file, these do not have any content.\nhttps://www.clearskysec.com/muddywater-targets-kurdish-groups-turkish-orgs/'}
- {'date': '2019-04', 'activity': 'The Iranian APT, MuddyWater, has been active since at least 2017. Most recently though, a new campaign, targeting Belarus, Turkey and Ukraine, has emerged that caught the attention of Check Point researchers.\nhttps://research.checkpoint.com/the-muddy-waters-of-apt-attacks/'}
- {'date': '2019-04', 'activity': 'Operation “BlackWater”\nNewly associated samples from April 2019 indicate attackers have added three distinct steps to their operations, allowing them to bypass certain security controls and suggesting that MuddyWater’s tactics, techniques and procedures (TTPs) have evolved to evade detection.\nhttps://blog.talosintelligence.com/2019/05/recent-muddywater-associated-blackwater.html'}
- {'date': '2019-06', 'activity': 'Clearsky has detected new and advanced attack vector used by MuddyWater to target governmental entities and the telecommunication sector. Notably, the TTP includes decoy documents exploiting CVE-2017-0199 as the first stage of the attack. This is followed by the second stage of the attack – communication with the hacked C2 servers and downloading a file infected with the macros.\nhttps://www.clearskysec.com/muddywater2/'}
- {'date': '2019-06', 'activity': 'We came across new campaignsthat seem to bear the markings of MuddyWater –a threat actor group with a history of targeting organizations in Middle Eastern and Asian countries. The group used new tools and payloads in campaigns over the first half of 2019, pointing to the continued work the group has put in since our last report on MuddyWaterin November 2018.\nhttps://documents.trendmicro.com/assets/white_papers/wp_new_muddywater_findings_uncovered.pdf'}
- {'date': '2019-12', 'activity': 'Group continues to be highly active in 2020, while tentative links to recently discovered PowGoop tool suggest possible retooling.\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/seedworm-apt-iran-middle-east'}
- {'date': '2019', 'activity': 'State-sponsored hackers abuse Slack API to steal airline data\nhttps://www.bleepingcomputer.com/news/security/state-sponsored-hackers-abuse-slack-api-to-steal-airline-data/'}
- {'date': '2020-09', 'activity': 'Operation “Quicksand”\nDuring September 2020, weidentified a new campaign targeting many prominent Israeli organizations.\nhttps://www.clearskysec.com/wp-content/uploads/2020/10/Operation-Quicksand.pdf'}
- {'date': '2020-10', 'activity': 'MSTIC has observed activity by the nation-state actor MERCURY using the CVE-2020-1472 exploit (ZeroLogon) in active campaigns over the last 2 weeks.\nhttps://www.zdnet.com/article/microsoft-says-iranian-hackers-are-exploiting-the-zerologon-vulnerability/'}
- {'date': '2020-12', 'activity': 'GitHub-hosted malware calculates Cobalt Strike payload from Imgur pic\nhttps://www.bleepingcomputer.com/news/security/github-hosted-malware-calculates-cobalt-strike-payload-from-imgur-pic/'}
- {'date': '2021-02', 'activity': 'Probable Iranian Cyber Actors, Static Kitten, Conducting Cyberespionage Campaign Targeting UAE and Kuwait Government Agencies\nhttps://www.anomali.com/blog/probable-iranian-cyber-actors-static-kitten-conducting-cyberespionage-campaign-targeting-uae-and-kuwait-government-agencies'}
- {'date': '2021-02', 'activity': 'Operation “Earth Vetala”\nEarth Vetala used spearphishing emails with embedded links to a legitimate file-sharing service to distribute their malicious package. The links were embedded within lure documents as well as emails.\nhttps://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html'}
- {'date': '2021-06', 'activity': 'Espionage Campaign Targets Telecoms Organizations across Middle East and Asia\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/espionage-campaign-telecoms-asia-middle-east'}
- {'date': '2021-11', 'activity': 'Iranian APT MuddyWater targets Turkish users via malicious PDFs, executables\nhttps://blog.talosintelligence.com/2022/01/iranian-apt-muddywater-targets-turkey.html'}
- {'date': '2021 Late', 'activity': 'New MuddyWater Threat: Old Kitten; New Tricks\nhttps://www.deepinstinct.com/blog/new-muddywater-threat-old-kitten-new-tricks'}
- {'date': '2022 Late', 'activity': 'APT groups muddying the waters for MSPs\nhttps://www.welivesecurity.com/2023/05/02/apt-groups-muddying-waters-msps/'}
- {'date': '2023-04', 'activity': 'MERCURY and DEV-1084: Destructive attack on hybrid environment\nhttps://www.microsoft.com/en-us/security/blog/2023/04/07/mercury-and-dev-1084-destructive-attack-on-hybrid-environment/'}
- {'date': '2023-04', 'activity': 'PhonyC2: Revealing a New Malicious Command & Control Framework by MuddyWater\nhttps://www.deepinstinct.com/blog/phonyc2-revealing-a-new-malicious-command-control-framework-by-muddywater'}
- {'date': '2023-05', 'activity': 'Microsoft: Iranian hacking groups join Papercut attack spree\nhttps://www.bleepingcomputer.com/news/security/microsoft-iranian-hacking-groups-join-papercut-attack-spree/'}
- {'date': '2023-07', 'activity': 'MuddyC2Go – Latest C2 Framework Used by Iranian APT MuddyWater Spotted in Israel\nhttps://www.deepinstinct.com/blog/muddyc2go-latest-c2-framework-used-by-iranian-apt-muddywater-spotted-in-israel'}
- {'date': '2023-10', 'activity': 'MuddyWater eN-Able spear-phishing with new TTPs\nhttps://www.deepinstinct.com/blog/muddywater-en-able-spear-phishing-with-new-ttps'}
- {'date': '2023-11', 'activity': 'Seedworm: Iranian Hackers Target Telecoms Orgs in North and East Africa\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/iran-apt-seedworm-africa-telecoms'}
- {'date': '2024-03', 'activity': 'Security Brief: TA450 Uses Embedded Links in PDF Attachments in Latest Campaign\nhttps://www.proofpoint.com/us/blog/threat-insight/security-brief-ta450-uses-embedded-links-pdf-attachments-latest-campaign'}
- {'date': '2024-05', 'activity': 'MuddyWater Threat Group Deploys New BugSleep Backdoor\nhttps://blog.checkpoint.com/research/muddywater-threat-group-deploys-new-bugsleep-backdoor/'}
- {'date': '2025-07', 'activity': 'Lookout Discovers Iranian APT MuddyWater Leveraging DCHSpy During Israel-Iran Conflict\nhttps://www.lookout.com/threat-intelligence/article/lookout-discovers-iranian-dchsy-surveillanceware'}

## Countries
- Iran

## Sectors
- Aviation
- Defense
- Education
- Energy
- Financial
- Food and Agriculture
- Gaming
- Government
- Healthcare
- High-Tech
- IT
- Media
- NGOs
- Oil and gas
- Shipping and Logistics
- Telecommunications
- Transportation

## References
- https://reaqta.com/2017/11/muddywater-apt-targeting-middle-east/
- https://www.symantec.com/blogs/threat-intelligence/seedworm-espionage-group
- https://www.cybercom.mil/Media/News/Article/2897570/iranian-intel-cyber-suite-of-malware-uses-open-source-tools/
- https://www.cisa.gov/uscert/ncas/alerts/aa22-055a
- https://blog.talosintelligence.com/2022/03/iranian-supergroup-muddywater.html
- https://www.group-ib.com/blog/muddywater-infrastructure/

## Graph Relationships
- USES -> tool: `bugsleep`
- USES -> tool: `chromecookiesview`
- USES -> tool: `chrome-passwords`
- USES -> tool: `cloudstats`
- USES -> tool: `cobalt-strike`
- USES -> tool: `crackmapexec`
- USES -> tool: `dchspy`
- USES -> tool: `delphstats`
- USES -> tool: `empireproject`
- USES -> tool: `fruityc2`
- USES -> tool: `koadic`
- USES -> tool: `lazagne`
- USES -> tool: `meterpreter`
- USES -> tool: `mimikatz`
- USES -> tool: `muddyc2go`
- USES -> tool: `mudwater`
- USES -> tool: `mzcookiesview`
- USES -> tool: `phonyc2`
- USES -> tool: `powermud`
- USES -> tool: `powersploit`
- USES -> tool: `powerstats`
- USES -> tool: `powgoop`
- USES -> tool: `prb-backdoor`
- USES -> tool: `quadagent`
- USES -> tool: `secure-socket-funneling`
- USES -> tool: `sharpstats`
- USES -> tool: `shootback`
- USES -> tool: `smbmap`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2017-02-activity-the-muddywater-attacks-are-primarily-against-middle-eastern-n-1990b5e5574b`
- RELATED_TO -> operation: `date-2018-01-activity-updated-tactics-techniques-and-procedures-in-spear-phishing-c-f70b435cf8c7`
- RELATED_TO -> operation: `date-2018-03-activity-campaign-possibly-connected-to-muddywater-surfaces-in-the-mid-2db6f988a393`
- RELATED_TO -> operation: `date-2018-05-activity-another-potential-muddywater-campaign-uses-powershell-based-p-d62265748e47`
- RELATED_TO -> operation: `date-2018-05-activity-we-recently-noticed-a-large-amount-of-spear-phishing-document-c12e2519f13c`
- RELATED_TO -> operation: `date-2018-09-activity-group-remains-highly-active-with-more-than-130-victims-in-30-60f05de95f82`
- RELATED_TO -> operation: `date-2018-11-activity-operations-in-lebanon-and-oman-nmuddywater-has-recently-been-f55441111458`
- RELATED_TO -> operation: `date-2019-04-activity-targeting-kurdish-political-groups-and-organizations-in-turke-681de41fc771`
- RELATED_TO -> operation: `date-2019-04-activity-the-iranian-apt-muddywater-has-been-active-since-at-least-201-3eebd2ab7b24`
- RELATED_TO -> operation: `date-2019-04-activity-operation-blackwater-nnewly-associated-samples-from-april-201-1747d961f221`
- RELATED_TO -> operation: `date-2019-06-activity-clearsky-has-detected-new-and-advanced-attack-vector-used-by-3aa63caf9c40`
- RELATED_TO -> operation: `date-2019-06-activity-we-came-across-new-campaignsthat-seem-to-bear-the-markings-of-53ed55f483c5`
- RELATED_TO -> operation: `date-2019-12-activity-group-continues-to-be-highly-active-in-2020-while-tentative-l-3015f4765213`
- RELATED_TO -> operation: `date-2019-activity-state-sponsored-hackers-abuse-slack-api-to-steal-airline-data-nh-b891409312fc`
- RELATED_TO -> operation: `date-2020-09-activity-operation-quicksand-nduring-september-2020-weidentified-a-new-eb5872e1ac64`
- RELATED_TO -> operation: `date-2020-10-activity-mstic-has-observed-activity-by-the-nation-state-actor-mercury-91b0b7cf8c8f`
- RELATED_TO -> operation: `date-2020-12-activity-github-hosted-malware-calculates-cobalt-strike-payload-from-i-fde4b9f81ff3`
- RELATED_TO -> operation: `date-2021-02-activity-probable-iranian-cyber-actors-static-kitten-conducting-cybere-c9bf878a3130`
- RELATED_TO -> operation: `date-2021-02-activity-operation-earth-vetala-nearth-vetala-used-spearphishing-email-d5889cab106c`
- RELATED_TO -> operation: `date-2021-06-activity-espionage-campaign-targets-telecoms-organizations-across-midd-ec561e1872df`
- RELATED_TO -> operation: `date-2021-11-activity-iranian-apt-muddywater-targets-turkish-users-via-malicious-pd-334cae45003f`
- RELATED_TO -> operation: `date-2021-late-activity-new-muddywater-threat-old-kitten-new-tricks-nhttps-www-deep-a6d3b0281938`
- RELATED_TO -> operation: `date-2022-late-activity-apt-groups-muddying-the-waters-for-msps-nhttps-www-welivese-74394cf3a23a`
- RELATED_TO -> operation: `date-2023-04-activity-mercury-and-dev-1084-destructive-attack-on-hybrid-environment-eadf42e0d63f`
- RELATED_TO -> operation: `date-2023-04-activity-phonyc2-revealing-a-new-malicious-command-control-framework-b-a417f164863c`
- RELATED_TO -> operation: `date-2023-05-activity-microsoft-iranian-hacking-groups-join-papercut-attack-spree-n-cc4a460eee7e`
- RELATED_TO -> operation: `date-2023-07-activity-muddyc2go-latest-c2-framework-used-by-iranian-apt-muddywater-3c3cdeb8499d`
- RELATED_TO -> operation: `date-2023-10-activity-muddywater-en-able-spear-phishing-with-new-ttps-nhttps-www-de-ee1b088fa8d4`
- RELATED_TO -> operation: `date-2023-11-activity-seedworm-iranian-hackers-target-telecoms-orgs-in-north-and-ea-4bd61d4eb98d`
- RELATED_TO -> operation: `date-2024-03-activity-security-brief-ta450-uses-embedded-links-in-pdf-attachments-i-0d6bf4e38804`
- RELATED_TO -> operation: `date-2024-05-activity-muddywater-threat-group-deploys-new-bugsleep-backdoor-nhttps-4f1724301ee4`
- RELATED_TO -> operation: `date-2025-07-activity-lookout-discovers-iranian-apt-muddywater-leveraging-dchspy-du-2fdba8692c29`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `gaming`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `iran`

