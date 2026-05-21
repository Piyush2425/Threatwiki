# CostaRicto

## Aliases
- None

## Description
(BlackBerry) During the past six months, the BlackBerry Research and Intelligence team have been monitoring a cyber-espionage campaign that is targeting disparate victims around the globe. The campaign, dubbed CostaRicto by BlackBerry, appears to be operated by “hackers-for-hire”, a group of APT mercenaries who possess bespoke malware tooling and complex VPN proxy and SSH tunnelling capabilities.
Mercenary groups offering APT-style attacks are becoming more and more popular. Their tactics, techniques, and procedures (TTPs) often resemble highly sophisticated state-sponsored campaigns, but the profiles and geography of their victims are far too diverse to be aligned with a single bad actor’s interests.
Although in theory the customers of a mercenary APT might include anyone who can afford it, the more sophisticated actors will naturally choose to work with patrons of the highest profile – be it large organizations, influential individuals, or even governments. Having a lot at stake, the cybercriminals must choose very carefully when selecting their commissions to avoid the risk of being exposed.

## Motivation
- Financial gain

## Known Tools
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [PowerSploit](../tools/powersploit.md) (used by 11 threat actors)
- [nmap](../tools/nmap.md) (used by 5 threat actors)
- [SombRAT](../tools/sombrat.md) (used by 2 threat actors)
- [CostaBricks](../tools/costabricks.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - +22 more groups
- **[PowerSploit](../tools/powersploit.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Dark Pink](../actors/dark-pink.md)
  - [FIN13](../actors/fin13.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [PowerPool](../actors/powerpool.md)
  - +2 more groups
- **[nmap](../tools/nmap.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [FIN13](../actors/fin13.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
- **[SombRAT](../tools/sombrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [UNC2447](../actors/unc2447.md)
- **[CostaBricks](../tools/costabricks.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://blogs.blackberry.com/en/2020/11/the-costaricto-campaign-cyber-espionage-outsourced

## Graph Relationships
- USES -> tool: `costabricks`
- USES -> tool: `nmap`
- USES -> tool: `powersploit`
- USES -> tool: `psexec`
- USES -> tool: `sombrat`
- OPERATES_IN -> country: `unknown`

