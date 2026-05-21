# DarkHotel

## Aliases
- APT-C-06
- SIG25
- Dubnium
- Fallout Team
- Shadow Crane
- CTG-1948
- Tungsten Bridge
- ATK 52
- Higaisa
- T-APT-02
- Luder
- Zigzag Hail
- TieOnJoe
- Purple Pygmy
- G0012
- G0126

## Description
(SecurityWeek) The activities of the DarkHotel advanced persistent threat (APT) actor came to light in November 2014, when Kaspersky published a report detailing a sophisticated cyberespionage campaign targeting business travelers in the Asia-Pacific region. The group has been around for nearly a decade and some researchers believe its members are Korean speakers.

The attackers targeted their victims using several methods, including through their hotel’s Wi-Fi, zero-day exploits and peer-to-peer (P2P) file sharing websites. Nearly one year later, the threat group was observed using new attack techniques and an exploit leaked from Italian spyware maker {{Hacking Team}}.

DarkHotel victims have been spotted in several countries, including North Korea, Russia, South Korea, Japan, Bangladesh, Thailand, Taiwan, China, the United States, India, Mozambique, Indonesia and Germany. Up until recently, the attacks appeared to focus on company executives, researchers and development personnel from sectors such as defense industrial base, military, energy, government, NGOs, electronics manufacturing, pharmaceutical, and medical.

In more recent DarkHotel attacks it has dubbed “Inexsmar,” security firm Bitdefender said the hackers targeted political figures, and they appeared to be using some new methods.

## Motivation
- Information theft and espionage

## Known Tools
- [GreezeBackdoor](../tools/greezebackdoor.md) (used by 2 threat actors)
- [Asruex](../tools/asruex.md) (used by 1 threat actors)
- [DarkHotel](../tools/darkhotel.md) (used by 1 threat actors)
- [DmaUp3.exe](../tools/dmaup3-exe.md) (used by 1 threat actors)
- [Karba](../tools/karba.md) (used by 1 threat actors)
- [msieckc.exe](../tools/msieckc-exe.md) (used by 1 threat actors)
- [Nemim](../tools/nemim.md) (used by 1 threat actors)
- [Pioneer](../tools/pioneer.md) (used by 1 threat actors)
- [Ramsay](../tools/ramsay.md) (used by 1 threat actors)
- [Retro](../tools/retro.md) (used by 1 threat actors)
- [Tapaoux](../tools/tapaoux.md) (used by 1 threat actors)
- [various-0-days-from-the-hacking-team-breach](../tools/various-0-days-from-the-hacking-team-breach.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[GreezeBackdoor](../tools/greezebackdoor.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Reaper, APT 37, Ricochet Chollima, ScarCruft](../actors/reaper-apt-37-ricochet-chollima-scarcruft.md)
- **[Asruex](../tools/asruex.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DarkHotel](../tools/darkhotel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DmaUp3.exe](../tools/dmaup3-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Karba](../tools/karba.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[msieckc.exe](../tools/msieckc-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Nemim](../tools/nemim.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pioneer](../tools/pioneer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Ramsay](../tools/ramsay.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Retro](../tools/retro.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tapaoux](../tools/tapaoux.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[various-0-days-from-the-hacking-team-breach](../tools/various-0-days-from-the-hacking-team-breach.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2010', 'activity': 'Operation “DarkHotel”\nTarget: The travelers are often top executives from a variety of industries doing business and outsourcing in the APAC region. Targets have included CEOs, senior vice presidents, sales and marketing directors and top R&D staff.\nMethod: spear-phishing targets with highly advanced Flash zero-day exploits that effectively evade the latest Windows and Adobe defenses, and yet they also imprecisely spread among large numbers of vague targets with peer-to-peer spreading tactics. Moreover, this crew’s most unusual characteristic is that for several years the Darkhotel APT has maintained a capability to use hotel networks to follow and hit selected targets as they travel around the world.\nhttps://securelist.com/the-darkhotel-apt/66779/\nhttps://www.recordedfuture.com/dark-hotel-malware/'}
- {'date': '2015', 'activity': 'Darkhotel’s attacks in 2015\nhttps://securelist.com/darkhotels-attacks-in-2015/71713/'}
- {'date': '2015-12', 'activity': 'Operation “Daybreak”\nMethod: Uses Flash zero-day exploit for CVE-2015-8651.\nNote: not the same operation as {{Reaper, APT 37, Ricochet Chollima, ScarCruft}}’s Operation “Daybreak”.'}
- {'date': '2016-09', 'activity': 'Operation “Inexsmar”\nTarget: seems to be used in a campaign that targets political figures rather than the usual corporate research and development personnel, CEOs and other senior corporate officials.\nMethod: This attack uses a new payload delivery mechanism rather than the consecrated zero-day exploitation techniques, blending social engineering with a relatively complex Trojan to infect its selected pool of victims.\nhttps://labs.bitdefender.com/2017/07/inexsmar-an-unusual-darkhotel-campaign/'}
- {'date': '2018-04', 'activity': 'Analysis of CVE-2018-8174 VBScript 0day and APT actor related to Office targeted attack\nhttps://blog.360totalsecurity.com/en/analysis-cve-2018-8174-vbscript-0day-apt-actor-related-office-targeted-attack/'}
- {'date': '2018-08', 'activity': 'Darkhotel APT is back: Zero-day vulnerability in Microsoft VBScript is exploited\nhttps://blog.360totalsecurity.com/en/darkhotel-apt-is-back-zero-day-vulnerability-in-microsoft-vbscript-is-exploited/'}
- {'date': '2020-01', 'activity': 'Darkhotel uses a new Zero-day vulnerability in the Internet Explorer scripting engine\nhttp://www.geekpark.net/news/254734'}
- {'date': '2020-03', 'activity': 'On March 15, 2020, ATR identified a malicious .lnk file that utilizes an infection chain similar to other known APT groups. This campaign was found to use C2 infrastructure that overlaps with the Korea-based APT group, Higaisia. The lure document, dropped by the .lnk file, was downloaded from the World Health Organization website, and is likely being used to target English-speaking individuals and entities.\nhttps://www.anomali.com/blog/covid-19-themes-are-being-utilized-by-threat-actors-of-varying-sophistication#When:14:00:00Z'}
- {'date': '2020-03', 'activity': 'Since March this year, more than 200 VPN servers have been compromised and many Chinese institutions abroad were under attack. In early April, the attack spread to government agencies in Beijing and Shanghai.\nhttp://blogs.360.cn/post/APT_Darkhotel_attacks_during_coronavirus_pandemic.html'}
- {'date': '2020-05', 'activity': 'Ramsay: A cyber-spionage toolkit tailored for air-apped networks\nhttps://www.welivesecurity.com/2020/05/13/ramsay-cyberespionage-toolkit-airgapped-networks/'}
- {'date': '2020-05', 'activity': 'In this latest incident, Higaisa used a malicious shortcut file ultimately responsible for creating a multi-stage attack that consists of several malicious scripts, payloads and decoy PDF documents.\nhttps://blog.malwarebytes.com/threat-analysis/2020/06/higaisa/'}
- {'date': '2020-05', 'activity': 'Operation “The Gh0st Remains the Same”\nIn this engagement, the victims received a compressed RAR folder that contained trojanized files. If the malicious files were engaged, they displayed decoy web pages associated with the software company “Zeplin”.\nhttps://blog.prevailion.com/2020/06/the-gh0st-remains-same8.html'}
- {'date': '2020-05', 'activity': 'Operation “PowerFall”\nIn May 2020, Kaspersky technologies prevented an attack on a South Korean company by a malicious script for Internet Explorer. Closer analysis revealed that the attack used a previously unknown full chain that consisted of two zero-day exploits: a remote code execution exploit for Internet Explorer and an elevation of privilege exploit for Windows.\nhttps://securelist.com/ie-and-windows-zero-day-operation-powerfall/97976/\nhttps://securelist.com/operation-powerfall-cve-2020-0986-and-variants/98329/'}
- {'date': '2021-11', 'activity': 'New DarkHotel APT attack chain identified\nhttps://www.zscaler.com/blogs/security-research/new-darkhotel-apt-attack-chain-identified'}
- {'date': '2021-12', 'activity': 'Suspected DarkHotel APT activity update\nhttps://www.trellix.com/en-us/about/newsroom/stories/threat-labs/suspected-darkhotel-apt-activity-update.html'}
- {'date': '2023', 'activity': "Attack Upgraded: Disclosure of DarkHotel Organization's Latest RPC Attack Components\nhttps://paper.seebug.org/3315/"}

## Countries
- South Korea

## Sectors
- Defense
- Energy
- Government
- Healthcare
- Hospitality
- NGOs
- Pharmaceutical
- Research
- Technology
- Chinese institutions abroad

## References
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/08070903/darkhotel_kl_07.11.pdf
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/08070901/darkhotelappendixindicators_kl.pdf
- https://www.securityweek.com/darkhotel-apt-uses-new-methods-target-politicians

## Graph Relationships
- USES -> tool: `asruex`
- USES -> tool: `darkhotel`
- USES -> tool: `dmaup3-exe`
- USES -> tool: `greezebackdoor`
- USES -> tool: `karba`
- USES -> tool: `msieckc-exe`
- USES -> tool: `nemim`
- USES -> tool: `pioneer`
- USES -> tool: `ramsay`
- USES -> tool: `retro`
- USES -> tool: `tapaoux`
- USES -> tool: `various-0-days-from-the-hacking-team-breach`
- RELATED_TO -> operation: `date-2010-activity-operation-darkhotel-ntarget-the-travelers-are-often-top-executiv-bb62ef94a8bc`
- RELATED_TO -> operation: `date-2015-activity-darkhotel-s-attacks-in-2015-nhttps-securelist-com-darkhotels-att-282f7883af4b`
- RELATED_TO -> operation: `date-2015-12-activity-operation-daybreak-nmethod-uses-flash-zero-day-exploit-for-cv-f3694e8df4bd`
- RELATED_TO -> operation: `date-2016-09-activity-operation-inexsmar-ntarget-seems-to-be-used-in-a-campaign-tha-b6c4d0b38617`
- RELATED_TO -> operation: `date-2018-04-activity-analysis-of-cve-2018-8174-vbscript-0day-and-apt-actor-related-fae5733b0c45`
- RELATED_TO -> operation: `date-2018-08-activity-darkhotel-apt-is-back-zero-day-vulnerability-in-microsoft-vbs-f5d668274bf3`
- RELATED_TO -> operation: `date-2020-01-activity-darkhotel-uses-a-new-zero-day-vulnerability-in-the-internet-e-e4a5ddd82f9b`
- RELATED_TO -> operation: `date-2020-03-activity-on-march-15-2020-atr-identified-a-malicious-lnk-file-that-uti-a14554cd77a4`
- RELATED_TO -> operation: `date-2020-03-activity-since-march-this-year-more-than-200-vpn-servers-have-been-com-096f51dbf566`
- RELATED_TO -> operation: `date-2020-05-activity-ramsay-a-cyber-spionage-toolkit-tailored-for-air-apped-networ-578e12b44e68`
- RELATED_TO -> operation: `date-2020-05-activity-in-this-latest-incident-higaisa-used-a-malicious-shortcut-fil-90bd294b2df4`
- RELATED_TO -> operation: `date-2020-05-activity-operation-the-gh0st-remains-the-same-nin-this-engagement-the-f9b6d40a7962`
- RELATED_TO -> operation: `date-2020-05-activity-operation-powerfall-nin-may-2020-kaspersky-technologies-preve-30017c599de7`
- RELATED_TO -> operation: `date-2021-11-activity-new-darkhotel-apt-attack-chain-identified-nhttps-www-zscaler-ee6af9ba2b88`
- RELATED_TO -> operation: `date-2021-12-activity-suspected-darkhotel-apt-activity-update-nhttps-www-trellix-co-6fd7134cf1f4`
- RELATED_TO -> operation: `date-2023-activity-attack-upgraded-disclosure-of-darkhotel-organization-s-latest-rp-c8ee4b772eef`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `research`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `chinese-institutions-abroad`
- OPERATES_IN -> country: `south-korea`

