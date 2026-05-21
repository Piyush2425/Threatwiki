# Sprite Spider, Gold Dupont

## Aliases
- Sprite Spider
- Gold Dupont

## Description
(CrowdStrike) In 2020, CrowdStrike Intelligence observed both SPRITE SPIDER (the operators of Defray777) and {{Carbanak, Anunak}} (the operators of DarkSide) deploy Linux versions of their respective ransomware families on ESXi hosts during BGH operations. While ransomware for Linux has existed for many years, BGH actors have historically not targeted Linux, much less ESXi specifically. ESXi is a type of hypervisor that runs on dedicated hardware and manages multiple virtual machines (VMs). With more organizations migrating to virtualization solutions to consolidate legacy IT systems, this is a natural target for ransomware operators looking to increase the impact against a victim.

All identified incidents were enabled by the acquisition of valid credentials. In four separate Defray777 incidents, SPRITE SPIDER used administrator credentials to log in through the vCenter web interface. In one instance, SPRITE SPIDER likely used the PyXie remote access trojan (RAT) LaZagne module to harvest vCenter administrator credentials stored in a web browser.

By targeting these hosts, ransomware operators are able to quickly encrypt multiple systems with relatively few actual ransomware deployments. Encrypting one ESXi server inflicts the same amount of damage as individually deploying ransomware on each VM hosted on a given server. Consequently, targeting ESXi hosts can also improve the speed of BGH operations. Additionally, due to their lack of conventional operating systems, ESXi hosts lack endpoint protection software that could prevent or detect ransomware attacks.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [Metasploit](../tools/metasploit.md) (used by 9 threat actors)
- [SharpHound](../tools/sharphound.md) (used by 4 threat actors)
- [Shifu](../tools/shifu.md) (used by 2 threat actors)
- [Defray777](../tools/defray777.md) (used by 1 threat actors)
- [PyXie](../tools/pyxie.md) (used by 1 threat actors)
- [SystemBC](../tools/systembc.md) (used by 1 threat actors)
- [Vatet](../tools/vatet.md) (used by 1 threat actors)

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
- **[Metasploit](../tools/metasploit.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Harvester](../actors/harvester.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MoneyTaker](../actors/moneytaker.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[SharpHound](../tools/sharphound.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Scattered Spider](../actors/scattered-spider.md)
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
- **[Shifu](../tools/shifu.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
- **[Defray777](../tools/defray777.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PyXie](../tools/pyxie.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SystemBC](../tools/systembc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Vatet](../tools/vatet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-08', 'activity': 'New Defray Ransomware Targets Education and Healthcare Verticals\nhttps://www.proofpoint.com/us/blog/threat-insight/new-defray-ransomware-targets-education-and-healthcare-verticals'}
- {'date': '2020-05', 'activity': 'Texas Courts hit by ransomware, network disabled to limit spread\nhttps://www.bleepingcomputer.com/news/security/texas-courts-hit-by-ransomware-network-disabled-to-limit-spread/'}
- {'date': '2020-06', 'activity': 'New Ransom X Ransomware used in Texas TxDOT cyberattack\nhttps://www.bleepingcomputer.com/news/security/new-ransom-x-ransomware-used-in-texas-txdot-cyberattack/'}
- {'date': '2020-08', 'activity': 'Business technology giant Konica Minolta hit by new ransomware\nhttps://www.bleepingcomputer.com/news/security/business-technology-giant-konica-minolta-hit-by-new-ransomware/'}
- {'date': '2020-09', 'activity': 'SoftServe hit by ransomware, Windows customization tool exploited\nhttps://www.bleepingcomputer.com/news/security/softserve-hit-by-ransomware-windows-customization-tool-exploited/'}
- {'date': '2020-09', 'activity': 'Leading U.S. laser developer IPG Photonics hit with ransomware\nhttps://www.bleepingcomputer.com/news/security/leading-us-laser-developer-ipg-photonics-hit-with-ransomware/'}
- {'date': '2020-09', 'activity': 'Government software provider Tyler Technologies hit by ransomware\nhttps://www.bleepingcomputer.com/news/security/government-software-provider-tyler-technologies-hit-by-ransomware/'}
- {'date': '2020-10', 'activity': "Montreal's STM public transport system hit by ransomware attack\nhttps://www.bleepingcomputer.com/news/security/montreals-stm-public-transport-system-hit-by-ransomware-attack/"}
- {'date': '2020-11', 'activity': "Brazil's court system under massive RansomExx ransomware attack\nhttps://www.bleepingcomputer.com/news/security/brazils-court-system-under-massive-ransomexx-ransomware-attack/"}
- {'date': '2020-11', 'activity': 'RansomExx ransomware also encrypts Linux systems\nhttps://www.bleepingcomputer.com/news/security/ransomexx-ransomware-also-encrypts-linux-systems/'}
- {'date': '2020-12', 'activity': "Hackers leak data from Embraer, world's third-largest airplane maker\nhttps://www.zdnet.com/article/hackers-leak-data-from-embraer-worlds-third-largest-airplane-maker/"}
- {'date': '2021-02', 'activity': 'French MNH health insurance company hit by RansomExx ransomware\nhttps://www.bleepingcomputer.com/news/security/french-mnh-health-insurance-company-hit-by-ransomexx-ransomware/'}
- {'date': '2021-02', 'activity': 'Hypervisor Jackpotting: CARBON SPIDER and SPRITE SPIDER Target ESXi Servers With Ransomware to Maximize Impact\nhttps://www.crowdstrike.com/blog/carbon-spider-sprite-spider-target-esxi-servers-with-ransomware/'}
- {'date': '2021-07', 'activity': "Ecuador's state-run CNT telco hit by RansomEXX ransomware\nhttps://www.bleepingcomputer.com/news/security/ecuadors-state-run-cnt-telco-hit-by-ransomexx-ransomware/"}
- {'date': '2021-08', 'activity': 'RansomEXX ransomware leaks files stolen from Italian luxury brand Zegna\nhttps://securityaffairs.co/wordpress/120898/data-breach/ransomexx-ransomware-zegna.html'}
- {'date': '2021-08', 'activity': 'Computer hardware giant GIGABYTE hit by RansomEXX ransomware\nhttps://www.bleepingcomputer.com/news/security/computer-hardware-giant-gigabyte-hit-by-ransomexx-ransomware/'}
- {'date': '2021-08', 'activity': 'Ransomware hits Lojas Renner, Brazil’s largest clothing store chain\nhttps://therecord.media/ransomware-hits-lojas-renner-brazils-largest-clothing-store-chain/'}
- {'date': '2022-03', 'activity': 'Ransomware group attacks Scottish mental health charity\nhttps://therecord.media/ransomware-group-attacks-scottish-mental-health-charity/'}
- {'date': '2022-10', 'activity': "RansomExx Leaks 52GB of Barcelona Health Centers' Data\nhttps://www.bankinfosecurity.com/ransomexx-leaks-52-gb-barcelona-health-centers-data-a-20260"}
- {'date': '2022-11', 'activity': 'RansomExx Upgrades to Rust\nhttps://securityintelligence.com/posts/ransomexx-upgrades-rust/'}

## Countries
- [Unknown]

## Sectors
- Education
- Healthcare
- Manufacturing
- Technology

## References
- https://www.neosecuretendencias2021.com/assets/pdfs/crowdstrike/2021%20Global%20Threat%20Report%20FINAL%20.pdf
- https://www.secureworks.com/research/threat-profiles/gold-dupont

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `defray777`
- USES -> tool: `lazagne`
- USES -> tool: `metasploit`
- USES -> tool: `pyxie`
- USES -> tool: `sharphound`
- USES -> tool: `shifu`
- USES -> tool: `systembc`
- USES -> tool: `vatet`
- RELATED_TO -> operation: `date-2017-08-activity-new-defray-ransomware-targets-education-and-healthcare-vertic-71e02488a139`
- RELATED_TO -> operation: `date-2020-05-activity-texas-courts-hit-by-ransomware-network-disabled-to-limit-spre-1a02c1396c8f`
- RELATED_TO -> operation: `date-2020-06-activity-new-ransom-x-ransomware-used-in-texas-txdot-cyberattack-nhttp-f65a881f9ce2`
- RELATED_TO -> operation: `date-2020-08-activity-business-technology-giant-konica-minolta-hit-by-new-ransomwar-60aacef9c8cd`
- RELATED_TO -> operation: `date-2020-09-activity-softserve-hit-by-ransomware-windows-customization-tool-exploi-3287395e04a4`
- RELATED_TO -> operation: `date-2020-09-activity-leading-u-s-laser-developer-ipg-photonics-hit-with-ransomware-13170ea514dc`
- RELATED_TO -> operation: `date-2020-09-activity-government-software-provider-tyler-technologies-hit-by-ransom-2a77b7a8ba9e`
- RELATED_TO -> operation: `date-2020-10-activity-montreal-s-stm-public-transport-system-hit-by-ransomware-atta-82ee15a64aa3`
- RELATED_TO -> operation: `date-2020-11-activity-brazil-s-court-system-under-massive-ransomexx-ransomware-atta-66fc121d19ee`
- RELATED_TO -> operation: `date-2020-11-activity-ransomexx-ransomware-also-encrypts-linux-systems-nhttps-www-b-1ca5f9780137`
- RELATED_TO -> operation: `date-2020-12-activity-hackers-leak-data-from-embraer-world-s-third-largest-airplane-a14cab2cf12c`
- RELATED_TO -> operation: `date-2021-02-activity-french-mnh-health-insurance-company-hit-by-ransomexx-ransomwa-a0640b7144a5`
- RELATED_TO -> operation: `date-2021-02-activity-hypervisor-jackpotting-carbon-spider-and-sprite-spider-target-980362b9dfff`
- RELATED_TO -> operation: `date-2021-07-activity-ecuador-s-state-run-cnt-telco-hit-by-ransomexx-ransomware-nht-a38d64c77ad3`
- RELATED_TO -> operation: `date-2021-08-activity-ransomexx-ransomware-leaks-files-stolen-from-italian-luxury-b-d96819bc156d`
- RELATED_TO -> operation: `date-2021-08-activity-computer-hardware-giant-gigabyte-hit-by-ransomexx-ransomware-92f9409ae3cc`
- RELATED_TO -> operation: `date-2021-08-activity-ransomware-hits-lojas-renner-brazil-s-largest-clothing-store-d095ab2a51a3`
- RELATED_TO -> operation: `date-2022-03-activity-ransomware-group-attacks-scottish-mental-health-charity-nhttp-d9d2600ee817`
- RELATED_TO -> operation: `date-2022-10-activity-ransomexx-leaks-52gb-of-barcelona-health-centers-data-nhttps-034ff3b1f428`
- RELATED_TO -> operation: `date-2022-11-activity-ransomexx-upgrades-to-rust-nhttps-securityintelligence-com-po-e7bddde4aefa`
- TARGETS -> sector: `education`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

