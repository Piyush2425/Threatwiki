# FunnyDream

## Aliases
- Red Hariasa
- Bronze Edgewood
- TAG-16

## Description
In early 2020 Kaspersky published a report based on its investigation of an ongoing attack campaign called “FunnyDream”. This Chinese-speaking actor has been active for at least a few years and possesses different implants with various capabilities.

Since mid-2018, researchers at Kaspersky saw continuing high activity from this threat actor and among their targets were a number of high-level government organisations as well as some political parties from various Asian countries including the Philippines, Thailand, Vietnam, and Malaysia.

The campaign comprises a number of cyber espionage tools with various capabilities. As of the latest monitoring of the global cybersecurity company, FunnyDream's espionage attacks are still ongoing.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [PCShare](../tools/pcshare.md) (used by 4 threat actors)
- [ccf32](../tools/ccf32.md) (used by 1 threat actors)
- [Chinoxy](../tools/chinoxy.md) (used by 1 threat actors)
- [Filepak](../tools/filepak.md) (used by 1 threat actors)
- [FilepakMonitor](../tools/filepakmonitor.md) (used by 1 threat actors)
- [FunnyDream](../tools/funnydream.md) (used by 1 threat actors)
- [Keyrecord](../tools/keyrecord.md) (used by 1 threat actors)
- [Md_client](../tools/md-client.md) (used by 1 threat actors)
- [ScreenCap](../tools/screencap.md) (used by 1 threat actors)
- [Tcp_transfer](../tools/tcp-transfer.md) (used by 1 threat actors)
- [TcpBridge](../tools/tcpbridge.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[PCShare](../tools/pcshare.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [Space Pirates](../actors/space-pirates.md)
  - [Tropic Trooper, Pirate Panda, APT 23, KeyBoy](../actors/tropic-trooper-pirate-panda-apt-23-keyboy.md)
- **[ccf32](../tools/ccf32.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Chinoxy](../tools/chinoxy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Filepak](../tools/filepak.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FilepakMonitor](../tools/filepakmonitor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FunnyDream](../tools/funnydream.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Keyrecord](../tools/keyrecord.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Md_client](../tools/md-client.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ScreenCap](../tools/screencap.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tcp_transfer](../tools/tcp-transfer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TcpBridge](../tools/tcpbridge.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government

## References
- https://www.digitalnewsasia.com/business/kaspersky-2019-apt-report-cyberspying-groups-hunt-intelligence-sea
- https://www.bitdefender.com/files/News/CaseStudies/study/379/Bitdefender-Whitepaper-Chinese-APT.pdf
- https://go.recordedfuture.com/hubfs/reports/cta-2021-1208.pdf

## Graph Relationships
- USES -> tool: `ccf32`
- USES -> tool: `chinoxy`
- USES -> tool: `filepak`
- USES -> tool: `filepakmonitor`
- USES -> tool: `funnydream`
- USES -> tool: `keyrecord`
- USES -> tool: `md-client`
- USES -> tool: `pcshare`
- USES -> tool: `screencap`
- USES -> tool: `tcpbridge`
- USES -> tool: `tcp-transfer`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

