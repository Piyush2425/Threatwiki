# ShaggyPanther

## Aliases
- None

## Description
(Kaspersky) We first discussed ShaggyPanther, a previously unseen malware and intrusion set targeting Taiwan and Malaysia, in a private report in January 2018. Related activities date back to more than a decade ago, with similar code maintaining compilation timestamps from 2004. Since then, ShaggyPanther activity has been detected in several more locations: most recently in Indonesia in July, and – somewhat surprisingly – in Syria in March. The newer 2018 and 2019 backdoor code maintains a new layer of obfuscation and no longer maintains clear-text C2 strings. Since our original release, we have identified an initial server-side infection vector from this actor, using SinoChopper/ChinaChopper, a commonly used web shell shared by multiple Chinese-speaking actors. SinoChopper not only performs host identification and backdoor delivery but also email archive theft and additional activity. Although not all incidents can be traced back to server-side exploitation, we did detect a couple of cases and obtained information about their staged install process. In 2019, we observed ShaggyPanther targeting Windows servers.

## Motivation
- Information theft and espionage

## Known Tools
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)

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

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government

## References
- https://securelist.com/ksb-2019-review-of-the-year/95394/

## Graph Relationships
- USES -> tool: `china-chopper`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

