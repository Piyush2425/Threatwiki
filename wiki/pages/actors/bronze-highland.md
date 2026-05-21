# Bronze Highland

## Aliases
- Evasive Panda
- Daggerfly
- Storm Cloud
- StormBamboo
- TAG-102
- TAG-112
- Digging Taurus

## Description
(SecureWorks) BRONZE HIGHLAND has been observed using spearphishing as an initial infection vector to deploy the MgBot remote access trojan against targets in Hong Kong. Third party reporting suggests the threat group also targets India, Malaysia and Taiwan and leverages Cobalt Strike and KsRemote Android Rat. CTU researchers assess with moderate confidence that BRONZE HIGHLAND operates on behalf of China and has a remit covering espionage against domestic human rights and pro-democracy advocates and nations neighbouring China.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [CloudScout](../tools/cloudscout.md) (used by 1 threat actors)
- [GIMMICK](../tools/gimmick.md) (used by 1 threat actors)
- [KsRemote](../tools/ksremote.md) (used by 1 threat actors)
- [Macma](../tools/macma.md) (used by 1 threat actors)
- [MgBot](../tools/mgbot.md) (used by 1 threat actors)
- [Nightdoor](../tools/nightdoor.md) (used by 1 threat actors)
- [RELOADEXT](../tools/reloadext.md) (used by 1 threat actors)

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
  - [Bronze Starlight](../actors/bronze-starlight.md)
  - +58 more groups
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
- **[CloudScout](../tools/cloudscout.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GIMMICK](../tools/gimmick.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KsRemote](../tools/ksremote.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Macma](../tools/macma.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MgBot](../tools/mgbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Nightdoor](../tools/nightdoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RELOADEXT](../tools/reloadext.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020', 'activity': 'Evasive Panda APT group delivers malware via updates for popular Chinese software\nhttps://www.welivesecurity.com/2023/04/26/evasive-panda-apt-group-malware-updates-popular-chinese-software/'}
- {'date': '2021 Late', 'activity': 'Storm Cloud on the Horizon: GIMMICK Malware Strikes at macOS\nhttps://www.volexity.com/blog/2022/03/22/storm-cloud-on-the-horizon-gimmick-malware-strikes-at-macos/'}
- {'date': '2022', 'activity': 'CloudScout: Evasive Panda scouting cloud services\nhttps://www.welivesecurity.com/en/eset-research/cloudscout-evasive-panda-scouting-cloud-services/'}
- {'date': '2022-11', 'activity': 'Daggerfly: APT Actor Targets Telecoms Company in Africa\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/apt-attacks-telecoms-africa-mgbot'}
- {'date': '2023 Mid', 'activity': 'StormBamboo Compromises ISP to Abuse Insecure Software Update Mechanisms\nhttps://www.volexity.com/blog/2024/08/02/stormbamboo-compromises-isp-to-abuse-insecure-software-update-mechanisms/'}
- {'date': '2023-09', 'activity': 'Evasive Panda leverages Monlam Festival to target Tibetans\nhttps://www.welivesecurity.com/en/eset-research/evasive-panda-leverages-monlam-festival-target-tibetans/'}
- {'date': '2024-05', 'activity': 'China-Nexus TAG-112 Compromises Tibetan Websites to Distribute Cobalt Strike\nhttps://go.recordedfuture.com/hubfs/reports/cta-cn-2024-1112.pdf'}
- {'date': '2024-07', 'activity': 'Daggerfly: Espionage Group Makes Major Update to Toolset\nhttps://symantec-enterprise-blogs.security.com/threat-intelligence/daggerfly-espionage-updated-toolset'}

## Countries
- China

## Sectors
- Telecommunications
- human rights and pro-democracy advocates

## References
- https://www.secureworks.com/research/threat-profiles
- https://blog.malwarebytes.com/threat-analysis/2020/07/chinese-apt-group-targets-india-and-hong-kong-using-new-variant-of-mgbot-malware/
- https://vb2020.vblocalhost.com/uploads/VB2020-43.pdf

## Graph Relationships
- USES -> tool: `cloudscout`
- USES -> tool: `cobalt-strike`
- USES -> tool: `gimmick`
- USES -> tool: `nightdoor`
- USES -> tool: `macma`
- USES -> tool: `mgbot`
- USES -> tool: `ksremote`
- USES -> tool: `reloadext`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2020-activity-evasive-panda-apt-group-delivers-malware-via-updates-for-popular-24f94daaa14a`
- RELATED_TO -> operation: `date-2021-late-activity-storm-cloud-on-the-horizon-gimmick-malware-strikes-at-macos-4b9dcba169e5`
- RELATED_TO -> operation: `date-2022-activity-cloudscout-evasive-panda-scouting-cloud-services-nhttps-www-weli-8a282072c5f9`
- RELATED_TO -> operation: `date-2022-11-activity-daggerfly-apt-actor-targets-telecoms-company-in-africa-nhttps-8169d5512fa8`
- RELATED_TO -> operation: `date-2023-mid-activity-stormbamboo-compromises-isp-to-abuse-insecure-software-updat-6374f93815f2`
- RELATED_TO -> operation: `date-2023-09-activity-evasive-panda-leverages-monlam-festival-to-target-tibetans-nh-c71ae37971cb`
- RELATED_TO -> operation: `date-2024-05-activity-china-nexus-tag-112-compromises-tibetan-websites-to-distribut-45e93d5d2bb6`
- RELATED_TO -> operation: `date-2024-07-activity-daggerfly-espionage-group-makes-major-update-to-toolset-nhttp-6dbc22b6f32c`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `human-rights-and-pro-democracy-advocates`
- OPERATES_IN -> country: `china`

