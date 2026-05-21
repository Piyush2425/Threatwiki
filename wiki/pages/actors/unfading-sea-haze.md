# Unfading Sea Haze

## Aliases
- None

## Description
(Bitdefender) Bitdefender researchers investigated a series of incidents at high-level organizations in countries of the South China Sea region, all performed by the same threat actor we track as Unfading Sea Haze. Based on the victimology and the cyber-attack’s aim, we believe the threat actor is aligned with China’s interests.
As tensions in the region rise, they are reflected in the intensification of activity on behalf of the Unfading Sea Haze actor, which uses new and improved tools and TTPs.
We noticed multiple times that the actor was regaining access to the victim’s systems either because of improper credential hygiene or because of bad patching strategies of the edge devices and exposed web services. Thus, this publication intends to raise awareness of the importance of respecting essential best practices that ensure security and to share with the community information that could help detect and disrupt Unfading Sea Haze’s espionage activities.

## Motivation
- Information theft and espionage

## Known Tools
- [DustyExfilTool](../tools/dustyexfiltool.md) (used by 1 threat actors)
- [EtherealGh0st](../tools/etherealgh0st.md) (used by 1 threat actors)
- [FluffyGh0st](../tools/fluffygh0st.md) (used by 1 threat actors)
- [InsidiousGh0st](../tools/insidiousgh0st.md) (used by 1 threat actors)
- [Ps2dllLoader](../tools/ps2dllloader.md) (used by 1 threat actors)
- [SerialPktdoor](../tools/serialpktdoor.md) (used by 1 threat actors)
- [SharpJSHandler](../tools/sharpjshandler.md) (used by 1 threat actors)
- [SharpZulip](../tools/sharpzulip.md) (used by 1 threat actors)
- [SilentGh0st](../tools/silentgh0st.md) (used by 1 threat actors)
- [Stubbedoor](../tools/stubbedoor.md) (used by 1 threat actors)
- [TranslucentGh0st](../tools/translucentgh0st.md) (used by 1 threat actors)
- [xkeylog](../tools/xkeylog.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DustyExfilTool](../tools/dustyexfiltool.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EtherealGh0st](../tools/etherealgh0st.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FluffyGh0st](../tools/fluffygh0st.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[InsidiousGh0st](../tools/insidiousgh0st.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Ps2dllLoader](../tools/ps2dllloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SerialPktdoor](../tools/serialpktdoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SharpJSHandler](../tools/sharpjshandler.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SharpZulip](../tools/sharpzulip.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SilentGh0st](../tools/silentgh0st.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Stubbedoor](../tools/stubbedoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TranslucentGh0st](../tools/translucentgh0st.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[xkeylog](../tools/xkeylog.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Government

## References
- https://blogapp.bitdefender.com/labs/content/files/2024/05/Bitdefender-Report-DeepDive-creat7721-en_EN.pdf

## Graph Relationships
- USES -> tool: `dustyexfiltool`
- USES -> tool: `etherealgh0st`
- USES -> tool: `fluffygh0st`
- USES -> tool: `insidiousgh0st`
- USES -> tool: `ps2dllloader`
- USES -> tool: `serialpktdoor`
- USES -> tool: `sharpjshandler`
- USES -> tool: `sharpzulip`
- USES -> tool: `silentgh0st`
- USES -> tool: `stubbedoor`
- USES -> tool: `translucentgh0st`
- USES -> tool: `xkeylog`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

