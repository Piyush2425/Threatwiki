# Volatile Cedar

## Aliases
- Dancing Salome
- DeftTorero
- VolcanicTimber
- Amethyst Rain
- G0123

## Description
(Check Point) Beginning in late 2012, the carefully orchestrated attack campaign we call Volatile Cedar has been targeting individuals, companies and institutions worldwide. This campaign, led by a persistent attacker group, has successfully penetrated a large number of targets using various attack techniques, and specifically, a custom-made malware implant codenamed Explosive. This report provides an extended technical analysis of Volatile Cedar and the Explosive malware.

We have seen clear evidence that Volatile Cedar has been active for almost 3 years. While many of the technical aspects of the threat are not considered “cutting edge”, the campaign has been continually and successfully operational throughout this entire timeline, evading detection by the majority of AV products. This success is due to a well-planned and carefully managed operation that constantly monitors its victims’ actions and rapidly responds to detection incidents.

## Motivation
- Information theft and espionage

## Known Tools
- [ASPXSpy](../tools/aspxspy.md) (used by 10 threat actors)
- [JuicyPotato](../tools/juicypotato.md) (used by 8 threat actors)
- [RottenPotato](../tools/rottenpotato.md) (used by 4 threat actors)
- [Adminer](../tools/adminer.md) (used by 1 threat actors)
- [Caterpillar](../tools/caterpillar.md) (used by 1 threat actors)
- [DirBuster](../tools/dirbuster.md) (used by 1 threat actors)
- [Explosive](../tools/explosive.md) (used by 1 threat actors)
- [GoBuster](../tools/gobuster.md) (used by 1 threat actors)
- [SharPyShell](../tools/sharpyshell.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ASPXSpy](../tools/aspxspy.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Agrius](../actors/agrius.md)
  - [APT 41](../actors/apt-41.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Night Dragon](../actors/night-dragon.md)
  - [TaskMasters](../actors/taskmasters.md)
  - +1 more groups
- **[JuicyPotato](../tools/juicypotato.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
- **[RottenPotato](../tools/rottenpotato.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
- **[Adminer](../tools/adminer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Caterpillar](../tools/caterpillar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DirBuster](../tools/dirbuster.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Explosive](../tools/explosive.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GoBuster](../tools/gobuster.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SharPyShell](../tools/sharpyshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-06', 'activity': 'After going public with our findings, we were provided with a new configuration belonging to a newly discovered sample we have never seen before.\nhttps://blog.checkpoint.com/2015/06/09/new-data-volatile-cedar/'}
- {'date': '2020 Early', 'activity': 'In early 2020, suspicious network activities and hacking tools were found in a range of companies.\nhttps://www.clearskysec.com/cedar/'}

## Countries
- Lebanon

## Sectors
- Education
- Government
- Hosting

## References
- https://www.checkpoint.com/downloads/volatile-cedar-technical-report.pdf
- https://securelist.com/sinkholing-volatile-cedar-dga-infrastructure/69421/
- https://securelist.com/defttorero-tactics-techniques-and-procedures/107610/

## Graph Relationships
- USES -> tool: `adminer`
- USES -> tool: `aspxspy`
- USES -> tool: `caterpillar`
- USES -> tool: `dirbuster`
- USES -> tool: `explosive`
- USES -> tool: `gobuster`
- USES -> tool: `juicypotato`
- USES -> tool: `rottenpotato`
- USES -> tool: `sharpyshell`
- RELATED_TO -> operation: `date-2015-06-activity-after-going-public-with-our-findings-we-were-provided-with-a-019c53b2fe5c`
- RELATED_TO -> operation: `date-2020-early-activity-in-early-2020-suspicious-network-activities-and-hacking-to-2c472d317a57`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `hosting`
- OPERATES_IN -> country: `lebanon`

