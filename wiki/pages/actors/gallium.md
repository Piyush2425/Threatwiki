# Gallium

## Aliases
- Phantom Panda
- Granite Typhoon
- Alloy Taurus
- G0093

## Description
(Microsoft) To compromise targeted networks, GALLIUM target unpatched internet-facing services using publicly available exploits and have been known to target vulnerabilities in WildFly/JBoss. Once persistence is established in a network, GALLIUM uses common techniques and tools like Mimikatz to obtain credentials that allows for lateral movement across the target network. Within compromised networks, GALLIUM makes no attempt to obfuscate their intent and are known to use common versions of malware and publicly available toolkits with small modifications. The operators rely on low cost and easy to replace infrastructure that consists of dynamic-DNS domains and regularly reused hop points.

This activity from GALLIUM has been identified predominantly through 2018 to mid-2019. GALLIUM is still active; however, activity levels have dropped when compared to what was previously observed.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)
- [nbtscan](../tools/nbtscan.md) (used by 16 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [WinRAR](../tools/winrar.md) (used by 12 threat actors)
- [HTran](../tools/htran.md) (used by 10 threat actors)
- [QuasarRAT](../tools/quasarrat.md) (used by 10 threat actors)
- [Windows Credentials Editor](../tools/windows-credentials-editor.md) (used by 9 threat actors)
- [Plink](../tools/plink.md) (used by 6 threat actors)
- [SoftEther VPN](../tools/softether-vpn.md) (used by 5 threat actors)
- [netcat](../tools/netcat.md) (used by 4 threat actors)
- [Reshell](../tools/reshell.md) (used by 2 threat actors)
- [BlackMould](../tools/blackmould.md) (used by 1 threat actors)
- [Gh0stCringe RAT](../tools/gh0stcringe-rat.md) (used by 1 threat actors)
- [PingPull](../tools/pingpull.md) (used by 1 threat actors)
- [QuarkBandit](../tools/quarkbandit.md) (used by 1 threat actors)
- [Sword2033](../tools/sword2033.md) (used by 1 threat actors)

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
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - +22 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Hurricane Panda](../actors/hurricane-panda.md)
  - +11 more groups
- **[nbtscan](../tools/nbtscan.md)**: used by **16** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - +7 more groups
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[WinRAR](../tools/winrar.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [MalKamak](../actors/malkamak.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - +3 more groups
- **[HTran](../tools/htran.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonOK](../actors/dragonok.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Moafee](../actors/moafee.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - [Scarlet Mimic](../actors/scarlet-mimic.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[QuasarRAT](../tools/quasarrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[Windows Credentials Editor](../tools/windows-credentials-editor.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN5](../actors/fin5.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
  - [Suckfly](../actors/suckfly.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[Plink](../tools/plink.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [HomeLand Justice](../actors/homeland-justice.md)
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
- **[SoftEther VPN](../tools/softether-vpn.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - [Operation Jacana](../actors/operation-jacana.md)
  - [ToddyCat](../actors/toddycat.md)
- **[netcat](../tools/netcat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Calypso](../actors/calypso.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- **[Reshell](../tools/reshell.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Earth Krahang](../actors/earth-krahang.md)
- **[BlackMould](../tools/blackmould.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Gh0stCringe RAT](../tools/gh0stcringe-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PingPull](../tools/pingpull.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[QuarkBandit](../tools/quarkbandit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sword2033](../tools/sword2033.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- stone-panda-apt-10-menupass

## Operations
- {'date': '2021-09', 'activity': 'Chinese Alloy Taurus Updates PingPull Malware\nhttps://unit42.paloaltonetworks.com/alloy-taurus/'}
- {'date': '2022 Early', 'activity': 'Persistent Attempts at Cyberespionage Against Southeast Asian Government Target Have Links to Alloy Taurus\nhttps://unit42.paloaltonetworks.com/alloy-taurus-targets-se-asian-government/'}
- {'date': '2022-06', 'activity': 'GALLIUM Expands Targeting Across Telecommunications, Government and Finance Sectors With New PingPull Tool\nhttps://unit42.paloaltonetworks.com/pingpull-gallium/'}

## Countries
- China

## Sectors
- Financial
- Government
- Telecommunications

## References
- https://www.microsoft.com/security/blog/2019/12/12/gallium-targeting-global-telecom/

## Graph Relationships
- USES -> tool: `blackmould`
- USES -> tool: `china-chopper`
- USES -> tool: `cobalt-strike`
- USES -> tool: `gh0stcringe-rat`
- USES -> tool: `htran`
- USES -> tool: `lazagne`
- USES -> tool: `mimikatz`
- USES -> tool: `nbtscan`
- USES -> tool: `netcat`
- USES -> tool: `pingpull`
- USES -> tool: `plink`
- USES -> tool: `poison-ivy`
- USES -> tool: `psexec`
- USES -> tool: `quarkbandit`
- USES -> tool: `quasarrat`
- USES -> tool: `reshell`
- USES -> tool: `softether-vpn`
- USES -> tool: `sword2033`
- USES -> tool: `windows-credentials-editor`
- USES -> tool: `winrar`
- RELATED_TO -> operation: `date-2021-09-activity-chinese-alloy-taurus-updates-pingpull-malware-nhttps-unit42-p-241a5abee0ea`
- RELATED_TO -> operation: `date-2022-early-activity-persistent-attempts-at-cyberespionage-against-southeast-as-d195d49284a1`
- RELATED_TO -> operation: `date-2022-06-activity-gallium-expands-targeting-across-telecommunications-governmen-803d5eb9f70b`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`
- RELATED_TO -> threat_actor: `stone-panda-apt-10-menupass`

