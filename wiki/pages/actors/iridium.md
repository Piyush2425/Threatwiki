# Iridium

## Aliases
- None

## Description
(Kaspersky) Iridium is an APT that uses proprietary techniques to bypass two-factor authentication for critical applications, according to security firm Resecurity.

A researcher has attributed a recently publicized attack on Citrix’ internal network to the Iranian-linked group known as Iridium – and said that the data heist involved 6 terabytes of sensitive data.

The culprit is an APT that uses proprietary techniques to bypass two-factor authentication for critical applications and services for further unauthorized access to virtual private networks and single sign-on systems, according to Resecurity.

“[Iridium] has hit more than 200 government agencies, oil and gas companies and technology companies, including Citrix Systems Inc.,” they said. Threatpost has reached out for further details as to how the firm is linking the APT to the attack and will update this post accordingly.

## Motivation
- Information theft and espionage

## Known Tools
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)
- [reGeorg](../tools/regeorg.md) (used by 8 threat actors)
- [Recon](../tools/recon.md) (used by 2 threat actors)
- [ckife-webshells](../tools/ckife-webshells.md) (used by 1 threat actors)
- [LazyCat](../tools/lazycat.md) (used by 1 threat actors)
- [Powerkatz](../tools/powerkatz.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - +11 more groups
- **[reGeorg](../tools/regeorg.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Dalbit](../actors/dalbit.md)
  - [Elephant Beetle](../actors/elephant-beetle.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Worok](../actors/worok.md)
- **[Recon](../tools/recon.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
- **[ckife-webshells](../tools/ckife-webshells.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LazyCat](../tools/lazycat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Powerkatz](../tools/powerkatz.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-12', 'activity': 'Attacks on Australian government\nhttps://www.scmagazine.com/home/security-news/apts-cyberespionage/iridium-cyberespionage-gang-behind-aussie-parliament-attacks/\nhttps://blog.yoroi.company/research/the-arsenal-behind-the-australian-parliament-hack/'}
- {'date': '2018-12', 'activity': 'Breach of Citrix\nhttps://threatpost.com/ranian-apt-6tb-data-citrix/142688/'}

## Countries
- Iran

## Sectors
- Government
- Oil and gas
- Technology

## References
- https://hub.packtpub.com/resecurity-reports-iriduim-behind-citrix-data-breach-200-government-agencies-oil-and-gas-companies-and-technology-companies-also-targeted/

## Graph Relationships
- USES -> tool: `china-chopper`
- USES -> tool: `lazycat`
- USES -> tool: `powerkatz`
- USES -> tool: `recon`
- USES -> tool: `regeorg`
- USES -> tool: `ckife-webshells`
- RELATED_TO -> operation: `date-2018-12-activity-attacks-on-australian-government-nhttps-www-scmagazine-com-ho-7e469e479c9f`
- RELATED_TO -> operation: `date-2018-12-activity-breach-of-citrix-nhttps-threatpost-com-ranian-apt-6tb-data-citrix-142688`
- TARGETS -> sector: `government`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `iran`

