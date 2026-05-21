# Chimera

## Aliases
- Bronze Vapor
- Red Charon
- THORIUM
- Tumbleweed Typhoon
- Nuclear Taurus
- G0114

## Description
(CyCraft) For nearly two years, our team monitored several attacks that targeted Taiwan’s semiconductor vendors. We believe these attacks originated from the same threat actor – Chimera – as  these attacks utilized similar tactics, techniques and even the same customized malware. The actor likely harvested various valid credentials via phishing emails or data breaches as their starting point to conduct their cyber attack on the vendors. Cobalt Strike was later used as their main RAT tool. To avoid detection, the Cobalt Strike RAT was often masqueraded as a Google Chrome Update. The RAT would then connect back to their C2 server. As these servers were in a public cloud server, it made it difficult to track. Subsequently, by compromising the AD server, the delicate malware – SkeletonKeyInjector – was invoked to implant a general key to allow LM, persistence and defense evasion. Although this malware was discovered for the first time, we have high confidence that these attacks were conducted by the same threat actor. Based on the stolen data, we infer that the actor’s goal was to harvest company trade secrets. The motive may be related to business competition or a country’s industrial strategy.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [SkeletonKeyInjector](../tools/skeletonkeyinjector.md) (used by 1 threat actors)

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
- **[SkeletonKeyInjector](../tools/skeletonkeyinjector.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017 Late', 'activity': 'Hackers spent 2+ years looting secrets of chipmaker NXP before being detected\nhttps://arstechnica.com/security/2023/11/hackers-spent-2-years-looting-secrets-of-chipmaker-nxp-before-being-detected/'}
- {'date': '2018 Late', 'activity': 'Operation “Skeleton Key”\nhttps://cycraft.com/download/%5BTLP-White%5D20200415%20Chimera_V4.1.pdf'}
- {'date': '2019-10', 'activity': 'NCC Group and Fox-IT have been tracking a threat group with a wide set of interests, from intellectual property (IP) from victims in the semiconductors industry through to passenger data from the airline industry.\nhttps://blog.fox-it.com/2021/01/12/abusing-cloud-services-to-fly-under-the-radar/'}

## Countries
- China

## Sectors
- Aviation
- High-Tech

## References
- https://cycraft.com/download/%5BTLP-White%5D20200415%20Chimera_V4.1.pdf

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `skeletonkeyinjector`
- RELATED_TO -> operation: `date-2017-late-activity-hackers-spent-2-years-looting-secrets-of-chipmaker-nxp-befo-f52b4d20c99b`
- RELATED_TO -> operation: `date-2018-late-activity-operation-skeleton-key-nhttps-cycraft-com-download-5btlp-wh-1310a91d2036`
- RELATED_TO -> operation: `date-2019-10-activity-ncc-group-and-fox-it-have-been-tracking-a-threat-group-with-a-86db94c57145`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `high-tech`
- OPERATES_IN -> country: `china`

