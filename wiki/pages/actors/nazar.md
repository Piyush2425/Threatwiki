# Nazar

## Aliases
- SIG37

## Description
(Epic Turla) It’s hard to understand the scope of this operation without access to victimology (e.g.: endpoint visibility or command-and-control sinkholing). Additionally, some possible timestomping muddies the water between this operation possible originating in 2008-2009 or actually coming into full force in 2010-2013 (the latter dates being corroborated by VT firstseen submission times and second-stage drop timestamps). There’s a level of variable developmental capability visible throughout the stages. Multiple components are abused commonly-available resources, while the orchestrator and two of the DLL drops actually display some developmental ingenuity (in the form of seemingly novel COM techniques). Far from the most advanced coding practices but definitely better than the sort of .NET garbage other ‘Farsi-speaking’ APTs have gotten away with in the past.

Somehow, this operation found its way onto the NSA’s radar pre-2013. As far as I can tell, it’s eluded specific coverage from the security industry. A possible scenario to account for the disparate visibility between the NSA and Western researchers when it comes to this cluster of activity is that these samples were exclusively encountered on Iranian boxes overlapping with EQGRP implants. Submissions of Nazar subcomponents from Iran (as well as privately shared visibility into historical and ongoing victimology clustered entirely on Iranian machines) could support that theory. Perhaps this is an internal monitoring framework (a la Attor) but given the sparse availability of historical data, I wouldn’t push that beyond a low-confidence assessment, at this time.

## Motivation
- Information theft and espionage

## Known Tools
- [Distribute.exe](../tools/distribute-exe.md) (used by 1 threat actors)
- [EYService](../tools/eyservice.md) (used by 1 threat actors)
- [GpUpdates.exe](../tools/gpupdates-exe.md) (used by 1 threat actors)
- [Microolap Packet Sniffer](../tools/microolap-packet-sniffer.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Distribute.exe](../tools/distribute-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[EYService](../tools/eyservice.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GpUpdates.exe](../tools/gpupdates-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Microolap Packet Sniffer](../tools/microolap-packet-sniffer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- None

## References
- https://www.epicturla.com/blog/the-lost-nazar
- https://research.checkpoint.com/2020/nazar-spirits-of-the-past/

## Graph Relationships
- USES -> tool: `distribute-exe`
- USES -> tool: `eyservice`
- USES -> tool: `gpupdates-exe`
- USES -> tool: `microolap-packet-sniffer`
- OPERATES_IN -> country: `iran`

