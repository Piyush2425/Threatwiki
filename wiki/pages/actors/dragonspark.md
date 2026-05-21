# DragonSpark

## Aliases
- None

## Description
(SentinelLabs) SentinelLabs has been monitoring recent attacks against East Asian organizations we track as ‘DragonSpark’. The attacks are characterized by the use of the little known open source SparkRAT and malware that attempts to evade detection through Golang source code interpretation.

The DragonSpark attacks represent the first concrete malicious activity where we observe the consistent use of the open source SparkRAT, a relatively new occurrence on the threat landscape. SparkRAT is multi-platform, feature-rich, and frequently updated with new features, making the RAT attractive to threat actors.

The Microsoft Security Threat Intelligence team reported in late December 2022 on indications of threat actors using SparkRAT. However, we have not observed concrete evidence linking DragonSpark to the activity documented in the report by Microsoft.

We observed that the threat actor behind the DragonSpark attacks uses Golang malware that interprets embedded Golang source code at runtime as a technique for hindering static analysis and evading detection by static analysis mechanisms. This uncommon technique provides threat actors with yet another means to evade detection mechanisms by obfuscating malware implementations.

## Motivation
- Information theft and espionage

## Known Tools
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)
- [BadPotato](../tools/badpotato.md) (used by 7 threat actors)
- [SharpToken](../tools/sharptoken.md) (used by 2 threat actors)
- [SparkRAT](../tools/sparkrat.md) (used by 2 threat actors)
- [GotoHTTP](../tools/gotohttp.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Hurricane Panda](../actors/hurricane-panda.md)
  - +11 more groups
- **[BadPotato](../tools/badpotato.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- **[SharpToken](../tools/sharptoken.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Silent Skimmer](../actors/operation-silent-skimmer.md)
- **[SparkRAT](../tools/sparkrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TAG-100](../actors/tag-100.md)
- **[GotoHTTP](../tools/gotohttp.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- None

## References
- https://www.sentinelone.com/labs/dragonspark-attacks-evade-detection-with-sparkrat-and-golang-source-code-interpretation/

## Graph Relationships
- USES -> tool: `badpotato`
- USES -> tool: `china-chopper`
- USES -> tool: `gotohttp`
- USES -> tool: `sharptoken`
- USES -> tool: `sparkrat`
- OPERATES_IN -> country: `china`

