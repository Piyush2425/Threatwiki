# Antlion

## Aliases
- None

## Description
(Symantec) Antlion is believed to have been involved in espionage activities since at least 2011, and this recent activity shows that it is still an actor to be aware of more than 10 years after it first appeared.

The length of time that Antlion was able to spend on victim networks is notable, with the group able to spend several months on victim networks, affording plenty of time to seek out and exfiltrate potentially sensitive information from infected organizations. The targeting of Taiwan is perhaps unsurprising given we know Chinese state-backed groups tend to be interested in organizations in that region.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [ProcDump](../tools/procdump.md) (used by 19 threat actors)
- [WinRAR](../tools/winrar.md) (used by 12 threat actors)
- [CheckID](../tools/checkid.md) (used by 1 threat actors)
- [EHAGBPSL](../tools/ehagbpsl.md) (used by 1 threat actors)
- [ENCODE MMC](../tools/encode-mmc.md) (used by 1 threat actors)
- [JpgRun](../tools/jpgrun.md) (used by 1 threat actors)
- [NetSessionEnum](../tools/netsessionenum.md) (used by 1 threat actors)
- [xPack](../tools/xpack.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +49 more groups
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - +22 more groups
- **[ProcDump](../tools/procdump.md)**: used by **19** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN13](../actors/fin13.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - +10 more groups
- **[WinRAR](../tools/winrar.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gallium](../actors/gallium.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [MalKamak](../actors/malkamak.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - +3 more groups
- **[CheckID](../tools/checkid.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EHAGBPSL](../tools/ehagbpsl.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ENCODE MMC](../tools/encode-mmc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[JpgRun](../tools/jpgrun.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NetSessionEnum](../tools/netsessionenum.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[xPack](../tools/xpack.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Financial
- Manufacturing

## References
- https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/china-apt-antlion-taiwan-financial-attacks

## Graph Relationships
- USES -> tool: `checkid`
- USES -> tool: `ehagbpsl`
- USES -> tool: `encode-mmc`
- USES -> tool: `jpgrun`
- USES -> tool: `netsessionenum`
- USES -> tool: `procdump`
- USES -> tool: `psexec`
- USES -> tool: `xpack`
- USES -> tool: `winrar`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `manufacturing`
- OPERATES_IN -> country: `china`

