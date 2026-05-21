# Operation Harvest

## Aliases
- None

## Description
(McAfee) Following a recent Incident Response, McAfee Enterprise‘s Advanced Threat Research (ATR) team worked with its Professional Services IR team to support a case that initially started as a malware incident but ultimately turned out to be a long-term cyber-attack.

The diagram reflecting our outcome insinuated that {{Emissary Panda, APT 27, LuckyMouse, Bronze Union}} and {{APT 41}} are the most likely candidates that overlap with the (sub-)techniques we observed.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [ProcDump](../tools/procdump.md) (used by 19 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [nbtscan](../tools/nbtscan.md) (used by 16 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [WinRAR](../tools/winrar.md) (used by 12 threat actors)
- [BadPotato](../tools/badpotato.md) (used by 7 threat actors)
- [SMBExec](../tools/smbexec.md) (used by 5 threat actors)
- [RottenPotato](../tools/rottenpotato.md) (used by 4 threat actors)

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
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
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
- **[ProcDump](../tools/procdump.md)**: used by **19** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN13](../actors/fin13.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - +10 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - +8 more groups
- **[nbtscan](../tools/nbtscan.md)**: used by **16** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gallium](../actors/gallium.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - +7 more groups
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [PassCV](../actors/passcv.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +3 more groups
- **[WinRAR](../tools/winrar.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gallium](../actors/gallium.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [MalKamak](../actors/malkamak.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - +3 more groups
- **[BadPotato](../tools/badpotato.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- **[SMBExec](../tools/smbexec.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [LightBasin](../actors/lightbasin.md)
  - [PowerPool](../actors/powerpool.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
- **[RottenPotato](../tools/rottenpotato.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Volatile Cedar](../actors/volatile-cedar.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- None

## References
- https://www.mcafee.com/blogs/enterprise/mcafee-enterprise-atr/operation-harvest-a-deep-dive-into-a-long-term-campaign/

## Graph Relationships
- USES -> tool: `badpotato`
- USES -> tool: `impacket`
- USES -> tool: `mimikatz`
- USES -> tool: `nbtscan`
- USES -> tool: `plugx`
- USES -> tool: `procdump`
- USES -> tool: `psexec`
- USES -> tool: `rottenpotato`
- USES -> tool: `smbexec`
- USES -> tool: `winnti`
- USES -> tool: `winrar`
- OPERATES_IN -> country: `china`

