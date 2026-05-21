# Flax Typhoon

## Aliases
- Ethereal Panda
- RedJuliett

## Description
(Microsoft) Flax Typhoon has been active since mid-2021 and has targeted government agencies and education, critical manufacturing, and information technology organizations in Taiwan. Some victims have also been observed elsewhere in Southeast Asia, as well as in North America and Africa. Flax Typhoon focuses on persistence, lateral movement, and credential access. As with any observed nation-state actor activity, Microsoft has directly notified targeted or compromised customers, providing them with important information needed to secure their environments.

Flax Typhoon is known to use the China Chopper web shell, Metasploit, Juicy Potato privilege escalation tool, Mimikatz, and SoftEther virtual private network (VPN) client. However, Flax Typhoon primarily relies on living-off-the-land techniques and hands-on-keyboard activity. Flax Typhoon achieves initial access by exploiting known vulnerabilities in public-facing servers and deploying web shells like China Chopper. Following initial access, Flax Typhoon uses command-line tools to first establish persistent access over the remote desktop protocol, then deploy a VPN connection to actor-controlled network infrastructure, and finally collect credentials from compromised systems. Flax Typhoon further uses this VPN access to scan for vulnerabilities on targeted systems and organizations from the compromised systems.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)
- [Metasploit](../tools/metasploit.md) (used by 9 threat actors)
- [JuicyPotato](../tools/juicypotato.md) (used by 8 threat actors)
- [BadPotato](../tools/badpotato.md) (used by 7 threat actors)
- [SoftEther VPN](../tools/softether-vpn.md) (used by 5 threat actors)

## Threat Actor Interconnection Index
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
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Hurricane Panda](../actors/hurricane-panda.md)
  - +11 more groups
- **[Metasploit](../tools/metasploit.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Harvester](../actors/harvester.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MoneyTaker](../actors/moneytaker.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[JuicyPotato](../tools/juicypotato.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Dalbit](../actors/dalbit.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Volatile Cedar](../actors/volatile-cedar.md)
- **[BadPotato](../tools/badpotato.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- **[SoftEther VPN](../tools/softether-vpn.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Gallium](../actors/gallium.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - [Operation Jacana](../actors/operation-jacana.md)
  - [ToddyCat](../actors/toddycat.md)

## Related Groups
- None

## Operations
- {'date': '2023 Mid', 'activity': 'Derailing the Raptor Train\nhttps://blog.lumen.com/derailing-the-raptor-train/'}
- {'date': '2023-11', 'activity': 'Chinese State-Sponsored RedJuliett Intensifies Taiwanese Cyber Espionage via Network Perimeter Exploitation\nhttps://go.recordedfuture.com/hubfs/reports/cta-cn-2024-0624.pdf'}

## Countries
- China

## Sectors
- Education
- Government
- IT
- Manufacturing

## References
- https://www.microsoft.com/en-us/security/blog/2023/08/24/flax-typhoon-using-legitimate-software-to-quietly-access-taiwanese-organizations/
- https://www.ic3.gov/CSA/2024/240918.pdf

## Graph Relationships
- USES -> tool: `china-chopper`
- USES -> tool: `badpotato`
- USES -> tool: `juicypotato`
- USES -> tool: `metasploit`
- USES -> tool: `mimikatz`
- USES -> tool: `softether-vpn`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2023-mid-activity-derailing-the-raptor-train-nhttps-blog-lumen-com-derailing-t-8b0b9a09fe5d`
- RELATED_TO -> operation: `date-2023-11-activity-chinese-state-sponsored-redjuliett-intensifies-taiwanese-cybe-7947ab4e8918`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- OPERATES_IN -> country: `china`

