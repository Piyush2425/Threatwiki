# Earth Lusca

## Aliases
- Bronze University
- Chromium
- Charcoal Typhoon
- Red Dev 10
- Red Scylla
- G1006

## Description
(Trend Micro) In this tech brief, we are going to expose a threat actor originating from China. Since the malware being used by the group, such as ShadowPad and Winnti, overlapped with other threat actors, its activities were attributed to other groups such as {{APT 41}}, Earth Baku, Sparkling Goblin, and the “Winnti” cluster in different reports. Our research reveals the different TTPs and the independent set of infrastructure that made us consider it a separate threat actor from the other known actors mentioned. Some reports named this threat actor “{{RedHotel, TAG-22}}” or “Fishmonger.” We decided to separate it from the Winnti umbrella and track this threat actor under the name “Earth Lusca.”
Our investigation of Earth Lusca started in mid-2021, when we discovered a campaign targeting customer service companies in China via a watering hole attack. Eventually, our monitoring and research lead to the publication of a blog post on a previously-unreported malware known as BIOPASS RAT. We continued monitoring the threat actor, eventually discovering a few more targeted operations against various targets worldwide. In this research, we will expose all of the groups TTPs and its current operations.
During our investigation, we also managed to reach some of the victims and gather interesting information from compromised servers that were used as watering holes. We were able to learn Earth Lusca’s reconnaissance and lateral movement techniques while working with our local incident response service team via our XDR system.

## Motivation
- Information theft and espionage
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [nbtscan](../tools/nbtscan.md) (used by 16 threat actors)
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [WinRAR](../tools/winrar.md) (used by 12 threat actors)
- [FRP](../tools/frp.md) (used by 9 threat actors)
- [BadPotato](../tools/badpotato.md) (used by 7 threat actors)
- [EarthWorm](../tools/earthworm.md) (used by 6 threat actors)
- [FunnySwitch](../tools/funnyswitch.md) (used by 4 threat actors)
- [AntSword](../tools/antsword.md) (used by 3 threat actors)
- [BIOPASS RAT](../tools/biopass-rat.md) (used by 2 threat actors)
- [fscan](../tools/fscan.md) (used by 2 threat actors)
- [PipeMon](../tools/pipemon.md) (used by 2 threat actors)
- [SprySOCKS](../tools/sprysocks.md) (used by 2 threat actors)
- [Behinder](../tools/behinder.md) (used by 1 threat actors)
- [Doraemon](../tools/doraemon.md) (used by 1 threat actors)
- [HUC Port Banner Scanner](../tools/huc-port-banner-scanner.md) (used by 1 threat actors)
- [KTLVdoor](../tools/ktlvdoor.md) (used by 1 threat actors)
- [lcx](../tools/lcx.md) (used by 1 threat actors)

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
- **[nbtscan](../tools/nbtscan.md)**: used by **16** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Gallium](../actors/gallium.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - +7 more groups
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +5 more groups
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PassCV](../actors/passcv.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +3 more groups
- **[WinRAR](../tools/winrar.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Gallium](../actors/gallium.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [MalKamak](../actors/malkamak.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - +3 more groups
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [Dalbit](../actors/dalbit.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [TAG-38](../actors/tag-38.md)
  - [ToddyCat](../actors/toddycat.md)
  - [Volt Typhoon](../actors/volt-typhoon.md)
- **[BadPotato](../tools/badpotato.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- **[EarthWorm](../tools/earthworm.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Velvet Ant](../actors/velvet-ant.md)
  - [Worok](../actors/worok.md)
- **[FunnySwitch](../tools/funnyswitch.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - [Winnti Group, Wicked Panda](../actors/winnti-group-wicked-panda.md)
- **[AntSword](../tools/antsword.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
- **[BIOPASS RAT](../tools/biopass-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
- **[fscan](../tools/fscan.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Tropic Trooper, Pirate Panda, APT 23, KeyBoy](../actors/tropic-trooper-pirate-panda-apt-23-keyboy.md)
- **[PipeMon](../tools/pipemon.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
- **[SprySOCKS](../tools/sprysocks.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
- **[Behinder](../tools/behinder.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Doraemon](../tools/doraemon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[HUC Port Banner Scanner](../tools/huc-port-banner-scanner.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KTLVdoor](../tools/ktlvdoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[lcx](../tools/lcx.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023 Early', 'activity': 'Earth Lusca Employs New Linux Backdoor, Uses Cobalt Strike for Lateral Movement\nhttps://www.trendmicro.com/en_us/research/23/i/earth-lusca-employs-new-linux-backdoor.html'}
- {'date': '2023-12', 'activity': 'Earth Lusca Uses Geopolitical Lure to Target Taiwan Before Elections\nhttps://www.trendmicro.com/en_us/research/24/b/earth-lusca-uses-geopolitical-lure-to-target-taiwan.html'}
- {'date': '2024-09', 'activity': 'Earth Lusca Uses KTLVdoor Backdoor for Multiplatform Intrusion\nhttps://www.trendmicro.com/en_us/research/24/i/earth-lusca-ktlvdoor.html'}

## Countries
- China

## Sectors
- Casinos and Gambling
- Education
- Government
- Media
- Telecommunications
- Covid-19 research organizations, religious movements that are banned in Mainland China, pro-democracy and human rights political organizations and various cryptocurrency trading platforms

## References
- https://www.trendmicro.com/content/dam/trendmicro/global/en/research/22/a/earth-lusca-employs-sophisticated-infrastructure-varied-tools-and-techniques/technical-brief-delving-deep-an-analysis-of-earth-lusca-operations.pdf
- https://www.microsoft.com/en-us/security/blog/2024/02/14/staying-ahead-of-threat-actors-in-the-age-of-ai/

## Graph Relationships
- USES -> tool: `antsword`
- USES -> tool: `badpotato`
- USES -> tool: `behinder`
- USES -> tool: `biopass-rat`
- USES -> tool: `cobalt-strike`
- USES -> tool: `doraemon`
- USES -> tool: `earthworm`
- USES -> tool: `frp`
- USES -> tool: `fscan`
- USES -> tool: `funnyswitch`
- USES -> tool: `huc-port-banner-scanner`
- USES -> tool: `lcx`
- USES -> tool: `ktlvdoor`
- USES -> tool: `mimikatz`
- USES -> tool: `nbtscan`
- USES -> tool: `pipemon`
- USES -> tool: `shadowpad-winnti`
- USES -> tool: `sprysocks`
- USES -> tool: `winnti`
- USES -> tool: `winrar`
- RELATED_TO -> operation: `date-2023-early-activity-earth-lusca-employs-new-linux-backdoor-uses-cobalt-strike-a9faa26e1b98`
- RELATED_TO -> operation: `date-2023-12-activity-earth-lusca-uses-geopolitical-lure-to-target-taiwan-before-el-ec5c6b3b19e2`
- RELATED_TO -> operation: `date-2024-09-activity-earth-lusca-uses-ktlvdoor-backdoor-for-multiplatform-intrusio-a2da61453a69`
- TARGETS -> sector: `casinos-and-gambling`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `covid-19-research-organizations-religious-movements-that-are-banned-in-mainland-chi-51e19d1cbad6`
- OPERATES_IN -> country: `china`

