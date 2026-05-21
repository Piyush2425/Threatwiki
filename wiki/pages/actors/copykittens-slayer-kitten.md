# CopyKittens, Slayer Kitten

## Aliases
- CopyKittens
- Slayer Kitten
- G0052

## Description
CopyKittens is an Iranian cyberespionage group that has been operating since at least 2013. It has targeted countries including Israel, Saudi Arabia, Turkey, the U.S., Jordan, and Germany. The group is responsible for the campaign known as Operation Wilted Tulip.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [EmpireProject](../tools/empireproject.md) (used by 10 threat actors)
- [Matryoshka RAT](../tools/matryoshka-rat.md) (used by 2 threat actors)
- [TDTESS](../tools/tdtess.md) (used by 2 threat actors)
- [Vminst](../tools/vminst.md) (used by 1 threat actors)
- [ZPP](../tools/zpp.md) (used by 1 threat actors)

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
- **[EmpireProject](../tools/empireproject.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [FIN10](../actors/fin10.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [LockBit Gang](../actors/lockbit-gang.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[Matryoshka RAT](../tools/matryoshka-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[TDTESS](../tools/tdtess.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[Vminst](../tools/vminst.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ZPP](../tools/zpp.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2013', 'activity': 'Operation “Wilted Tulip”\nIn this report, Trend Micro and ClearSky expose a vast espionage apparatus spanning the entire time the group has been active. It includes recent incidents as well as older ones that have not been publicly reported; new malware; exploitation, delivery and command and control infrastructure; and the group’s modus operandi. We dubbed this activity Operation Wilted Tulip.\nhttps://www.clearskysec.com/wp-content/uploads/2017/07/Operation_Wilted_Tulip.pdf'}
- {'date': '2015', 'activity': 'CopyKittens has conducted at least three waves of cyber-attacks in the past year. In each of the attacks the infection method was almost identical and included an extraordinary number of stages used to avoid detection. As with other common threat actors, the group relies on social engineering methods to deceive its targets prior to infection.\nhttps://s3-eu-west-1.amazonaws.com/minervaresearchpublic/CopyKittens/CopyKittens.pdf'}
- {'date': '2017-01', 'activity': 'Breach of the Israeli newspaper Jerusalem Post\nAs part of our monitoring of Iranian threat agents activities, we have detected that since October 2016 and until the end of January 2017, the Jerusalem Post, as well as multiple other Israeli websites and one website in the Palestinian Authority were compromised by Iranian threat agent CopyKittens.\nhttps://www.clearskysec.com/copykitten-jpost/'}

## Countries
- Iran

## Sectors
- Defense
- Education
- Government
- IT
- Media

## References
- None

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `empireproject`
- USES -> tool: `matryoshka-rat`
- USES -> tool: `tdtess`
- USES -> tool: `vminst`
- USES -> tool: `zpp`
- RELATED_TO -> operation: `date-2013-activity-operation-wilted-tulip-nin-this-report-trend-micro-and-clearsky-bba087e10dd8`
- RELATED_TO -> operation: `date-2015-activity-copykittens-has-conducted-at-least-three-waves-of-cyber-attacks-0134bfd3f9da`
- RELATED_TO -> operation: `date-2017-01-activity-breach-of-the-israeli-newspaper-jerusalem-post-nas-part-of-ou-ddb0c6290e25`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `iran`

