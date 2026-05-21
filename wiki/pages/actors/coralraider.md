# CoralRaider

## Aliases
- None

## Description
(Talos) Cisco Talos discovered a new threat actor we’re calling “CoralRaider” that we believe is of Vietnamese origin and financially motivated. CoralRaider has been operating since at least 2023, targeting victims in several Asian and Southeast Asian countries.

This group focuses on stealing victims’ credentials, financial data, and social media accounts, including business and advertisement accounts.

They use RotBot, a customized variant of QuasarRAT, and XClient stealer as payloads in the campaign we analyzed.

The actor uses the dead drop technique, abusing a legitimate service to host the C2 configuration file and uncommon living-off-the-land binaries (LoLBins), including Windows Forfiles.exe and FoDHelper.exe

## Motivation
- Financial gain

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [LummaC2](../tools/lummac2.md) (used by 4 threat actors)
- [NetSupport Manager](../tools/netsupport-manager.md) (used by 4 threat actors)
- [Rhadamanthys](../tools/rhadamanthys.md) (used by 2 threat actors)
- [RotBot](../tools/rotbot.md) (used by 1 threat actors)
- [XClient](../tools/xclient.md) (used by 1 threat actors)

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
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups
- **[LummaC2](../tools/lummac2.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Angry Likho](../actors/angry-likho.md)
  - [Scattered Spider](../actors/scattered-spider.md)
  - [Scully Spider, TA547](../actors/scully-spider-ta547.md)
- **[NetSupport Manager](../tools/netsupport-manager.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [FIN7](../actors/fin7.md)
  - [Scully Spider, TA547](../actors/scully-spider-ta547.md)
  - [TA511](../actors/ta511.md)
- **[Rhadamanthys](../tools/rhadamanthys.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Scully Spider, TA547](../actors/scully-spider-ta547.md)
- **[RotBot](../tools/rotbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XClient](../tools/xclient.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-02', 'activity': 'Suspected CoralRaider continues to expand victimology using three information stealers\nhttps://blog.talosintelligence.com/suspected-coralraider-continues-to-expand-victimology-using-three-information-stealers/'}

## Countries
- Vietnam

## Sectors
- None

## References
- https://blog.talosintelligence.com/coralraider-targets-socialmedia-accounts/

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `lummac2`
- USES -> tool: `netsupport-manager`
- USES -> tool: `rhadamanthys`
- USES -> tool: `rotbot`
- USES -> tool: `xclient`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2024-02-activity-suspected-coralraider-continues-to-expand-victimology-using-t-ad3841e65d2b`
- OPERATES_IN -> country: `vietnam`

