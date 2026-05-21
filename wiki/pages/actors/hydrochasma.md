# Hydrochasma

## Aliases
- None

## Description
(Symantec) Shipping companies and medical laboratories in Asia are being targeted in a likely intelligence-gathering campaign that relies exclusively on publicly available and living-off-the-land tools.

Hydrochasma, the threat actor behind this campaign, has not been linked to any previously identified group, but appears to have a possible interest in industries that may be involved in COVID-19-related treatments or vaccines.

This activity has been ongoing since at least October 2022. While Symantec, by Broadcom Software, did not see any data being exfiltrated in this campaign, the targets, as well as some of the tools used, indicate that the most likely motivation in this campaign is intelligence gathering.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [ProcDump](../tools/procdump.md) (used by 19 threat actors)
- [SoftEther VPN](../tools/softether-vpn.md) (used by 5 threat actors)
- [GO Simple Tunnel](../tools/go-simple-tunnel.md) (used by 3 threat actors)
- [BrowserGhost](../tools/browserghost.md) (used by 1 threat actors)
- [HackBrowserData](../tools/hackbrowserdata.md) (used by 1 threat actors)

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
- **[ProcDump](../tools/procdump.md)**: used by **19** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN13](../actors/fin13.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - +10 more groups
- **[SoftEther VPN](../tools/softether-vpn.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Operation Jacana](../actors/operation-jacana.md)
  - [ToddyCat](../actors/toddycat.md)
- **[GO Simple Tunnel](../tools/go-simple-tunnel.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
- **[BrowserGhost](../tools/browserghost.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[HackBrowserData](../tools/hackbrowserdata.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Healthcare
- Shipping and Logistics

## References
- https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/hydrochasma-asia-medical-shipping-intelligence-gathering

## Graph Relationships
- USES -> tool: `browserghost`
- USES -> tool: `cobalt-strike`
- USES -> tool: `go-simple-tunnel`
- USES -> tool: `hackbrowserdata`
- USES -> tool: `procdump`
- USES -> tool: `softether-vpn`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `shipping-and-logistics`
- OPERATES_IN -> country: `unknown`

