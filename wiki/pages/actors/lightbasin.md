# LightBasin

## Aliases
- UNC1945
- TH-239
- DecisiveArchitect
- Luminal Panda

## Description
(CrowdStrike) CrowdStrike Services, CrowdStrike Intelligence and Falcon OverWatch™ have investigated multiple intrusions within the telecommunications sector from a sophisticated actor tracked as the LightBasin activity cluster, also publicly known as UNC1945. Active since at least 2016, LightBasin employs significant operational security (OPSEC) measures, primarily establishing implants across Linux and Solaris servers, with a particular focus on specific telecommunications systems,1 and only interacting with Windows systems as needed. LightBasin’s focus on Linux and Solaris systems is likely due to the combination of critical telecommunications infrastructure running on those operating systems, in addition to the comparatively lax security measures and monitoring solutions on Linux/Solaris systems that are typically in place on Windows operating systems within an organization.

LightBasin managed to initially compromise one of the telecommunication companies in a recent CrowdStrike Services investigation by leveraging external DNS (eDNS) servers — which are part of the General Packet Radio Service (GPRS) network and play a role in roaming between different mobile operators — to connect directly to and from other compromised telecommunication companies’ GPRS networks via SSH and through previously established implants. CrowdStrike identified evidence of at least 13 telecommunication companies across the world compromised by LightBasin dating back to at least 2019.

There is some overlap with {{UNC2891}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [FRP](../tools/frp.md) (used by 9 threat actors)
- [SMBExec](../tools/smbexec.md) (used by 5 threat actors)
- [Tiny SHell](../tools/tiny-shell.md) (used by 5 threat actors)
- [PupyRAT](../tools/pupyrat.md) (used by 4 threat actors)
- [SLAPSTICK](../tools/slapstick.md) (used by 2 threat actors)
- [STEELCORGI](../tools/steelcorgi.md) (used by 2 threat actors)
- [CordScan](../tools/cordscan.md) (used by 1 threat actors)
- [EVILSUN](../tools/evilsun.md) (used by 1 threat actors)
- [LEMONSTICK](../tools/lemonstick.md) (used by 1 threat actors)
- [LOGBLEACH](../tools/logbleach.md) (used by 1 threat actors)
- [OKSOLO](../tools/oksolo.md) (used by 1 threat actors)
- [OPENSHACKLE](../tools/openshackle.md) (used by 1 threat actors)
- [ProxyChains](../tools/proxychains.md) (used by 1 threat actors)
- [SIGTRANslator](../tools/sigtranslator.md) (used by 1 threat actors)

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
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [TAG-38](../actors/tag-38.md)
  - [ToddyCat](../actors/toddycat.md)
  - [Volt Typhoon](../actors/volt-typhoon.md)
- **[SMBExec](../tools/smbexec.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PowerPool](../actors/powerpool.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
- **[Tiny SHell](../tools/tiny-shell.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [FIN13](../actors/fin13.md)
  - [UNC2891](../actors/unc2891.md)
  - [UNC3886](../actors/unc3886.md)
- **[PupyRAT](../tools/pupyrat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Cutting Kitten, TG-2889](../actors/cutting-kitten-tg-2889.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[SLAPSTICK](../tools/slapstick.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [UNC2891](../actors/unc2891.md)
- **[STEELCORGI](../tools/steelcorgi.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [UNC2891](../actors/unc2891.md)
- **[CordScan](../tools/cordscan.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EVILSUN](../tools/evilsun.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LEMONSTICK](../tools/lemonstick.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LOGBLEACH](../tools/logbleach.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OKSOLO](../tools/oksolo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OPENSHACKLE](../tools/openshackle.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ProxyChains](../tools/proxychains.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SIGTRANslator](../tools/sigtranslator.md)**: used by **1** threat actors.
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
- IT
- Telecommunications

## References
- https://www.crowdstrike.com/blog/an-analysis-of-lightbasin-telecommunications-attacks/
- https://www.mandiant.com/resources/live-off-the-land-an-overview-of-unc1945
- https://www.crowdstrike.com/en-us/blog/liminal-panda-telecom-sector-threats/

## Graph Relationships
- USES -> tool: `cordscan`
- USES -> tool: `evilsun`
- USES -> tool: `frp`
- USES -> tool: `impacket`
- USES -> tool: `lemonstick`
- USES -> tool: `logbleach`
- USES -> tool: `oksolo`
- USES -> tool: `openshackle`
- USES -> tool: `proxychains`
- USES -> tool: `pupyrat`
- USES -> tool: `sigtranslator`
- USES -> tool: `slapstick`
- USES -> tool: `smbexec`
- USES -> tool: `steelcorgi`
- USES -> tool: `tiny-shell`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `it`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

