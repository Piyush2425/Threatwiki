# PassCV

## Aliases
- None

## Description
(Cylance) Snorre Fagerland of Blue Coat Systems first coined the term PassCV in a blog post. His post provides a good introduction to the group and covers some of the older infrastructure, stolen code-signing certificate reuse, and other connections associated with the PassCV malware. There are several clues alluding to the possibility that multiple groups may be utilizing the same stolen signing certificates, but at this time SPEAR believes the current attacks are more likely being perpetrated by a single group employing multiple publicly available Remote Administration Tools (RATs).

The PassCV group has been operating with continued success and has already started to expand their malware repertoire into different off-the-shelf RATs and custom code. SPEAR identified eighteen previously undisclosed stolen Authenticode certificates. These certificates were originally issued to companies and individuals scattered across China, Taiwan, Korea, Europe, the United States and Russia.

The PassCV group typically utilized publicly available RATs in addition to some custom code, which ultimately provided backdoor functionality to affected systems via phony resumes and curriculum vitae (CVs). PassCV continues to maintain a heavy reliance on obfuscated and signed versions of older RATs like ZxShell and Ghost RAT, which have remained a favorite of the wider Chinese criminal community since their initial public release.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [NetWire RC](../tools/netwire-rc.md) (used by 7 threat actors)
- [ZXShell](../tools/zxshell.md) (used by 5 threat actors)
- [Excalibur](../tools/excalibur.md) (used by 1 threat actors)
- [Kitkiot](../tools/kitkiot.md) (used by 1 threat actors)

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
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +3 more groups
- **[NetWire RC](../tools/netwire-rc.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Armor Piercer](../actors/operation-armor-piercer.md)
  - [RATicate](../actors/raticate.md)
  - [TA2541](../actors/ta2541.md)
- **[ZXShell](../tools/zxshell.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- **[Excalibur](../tools/excalibur.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Kitkiot](../tools/kitkiot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Online video game companies

## References
- https://threatvector.cylance.com/en_us/home/digitally-signed-malware-targeting-gaming-companies.html

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `excalibur`
- USES -> tool: `gh0st-rat`
- USES -> tool: `kitkiot`
- USES -> tool: `netwire-rc`
- USES -> tool: `winnti`
- USES -> tool: `zxshell`
- TARGETS -> sector: `online-video-game-companies`
- OPERATES_IN -> country: `china`

