# Scarlet Mimic

## Aliases
- Golfing Taurus
- G0029

## Description
Scarlet Mimic is a threat group that has targeted minority rights activists. This group has not been directly linked to a government source, but the group’s motivations appear to overlap with those of the Chinese government. While there is some overlap between IP addresses used by Scarlet Mimic and {{Putter Panda, APT 2}}, it has not been concluded that the groups are the same.

(Palo Alto) The attacks began over four years ago and their targeting pattern suggests that this adversary’s primary mission is to gather information about minority rights activists. We do not have evidence directly linking these attacks to a government source, but the information derived from these activities supports an assessment that a group or groups with motivations similar to the stated position of the Chinese government in relation to these targets is involved.

The attacks we attribute to Scarlet Mimic have primarily targeted Uyghur and Tibetan activists as well as those who are interested in their causes. Both the Tibetan community and the Uyghurs, a Turkic Muslim minority residing primarily in northwest China, have been targets of multiple sophisticated attacks in the past decade. Both also have history of strained relationships with the government of the People’s Republic of China (PRC), though we do not have evidence that links Scarlet Mimic attacks to the PRC.

Scarlet Mimic attacks have also been identified against government organizations in Russia and India, who are responsible for tracking activist and terrorist activities. While we do not know the precise target of each of the Scarlet Mimic attacks, many of them align to the patterns described above.

## Motivation
- Information theft and espionage

## Known Tools
- [HTran](../tools/htran.md) (used by 10 threat actors)
- [Elirks](../tools/elirks.md) (used by 3 threat actors)
- [BrutishCommand](../tools/brutishcommand.md) (used by 1 threat actors)
- [CallMe](../tools/callme.md) (used by 1 threat actors)
- [CrypticConvo](../tools/crypticconvo.md) (used by 1 threat actors)
- [FakeFish](../tools/fakefish.md) (used by 1 threat actors)
- [FakeHighFive](../tools/fakehighfive.md) (used by 1 threat actors)
- [FakeM](../tools/fakem.md) (used by 1 threat actors)
- [FullThrottle](../tools/fullthrottle.md) (used by 1 threat actors)
- [MobileOrder](../tools/mobileorder.md) (used by 1 threat actors)
- [PiggyBack](../tools/piggyback.md) (used by 1 threat actors)
- [Psylo](../tools/psylo.md) (used by 1 threat actors)
- [RaidBase](../tools/raidbase.md) (used by 1 threat actors)
- [SkiBoot](../tools/skiboot.md) (used by 1 threat actors)
- [SubtractThis](../tools/subtractthis.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[HTran](../tools/htran.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonOK](../actors/dragonok.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gallium](../actors/gallium.md)
  - [Moafee](../actors/moafee.md)
  - [Operation Diplomatic Specter](../actors/operation-diplomatic-specter.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[Elirks](../tools/elirks.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Blackgear](../actors/blackgear.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
- **[BrutishCommand](../tools/brutishcommand.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CallMe](../tools/callme.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CrypticConvo](../tools/crypticconvo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FakeFish](../tools/fakefish.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FakeHighFive](../tools/fakehighfive.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FakeM](../tools/fakem.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FullThrottle](../tools/fullthrottle.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MobileOrder](../tools/mobileorder.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PiggyBack](../tools/piggyback.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Psylo](../tools/psylo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RaidBase](../tools/raidbase.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SkiBoot](../tools/skiboot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SubtractThis](../tools/subtractthis.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-08', 'activity': 'CPR analyzes A 7-year mobile surveillance campaign targeting largest minority in China\nhttps://blog.checkpoint.com/2022/09/22/cpr-analyzes-a-7-year-mobile-surveillance-campaign-targeting-largest-minority-in-china/'}

## Countries
- China

## Sectors
- None

## References
- https://unit42.paloaltonetworks.com/scarlet-mimic-years-long-espionage-targets-minority-activists/

## Graph Relationships
- USES -> tool: `brutishcommand`
- USES -> tool: `callme`
- USES -> tool: `crypticconvo`
- USES -> tool: `elirks`
- USES -> tool: `fakefish`
- USES -> tool: `fakehighfive`
- USES -> tool: `fakem`
- USES -> tool: `fullthrottle`
- USES -> tool: `htran`
- USES -> tool: `mobileorder`
- USES -> tool: `piggyback`
- USES -> tool: `psylo`
- USES -> tool: `raidbase`
- USES -> tool: `skiboot`
- USES -> tool: `subtractthis`
- RELATED_TO -> operation: `date-2022-08-activity-cpr-analyzes-a-7-year-mobile-surveillance-campaign-targeting-a88085fc89bb`
- OPERATES_IN -> country: `china`

