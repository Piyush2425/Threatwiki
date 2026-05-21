# Operation Triangulation

## Aliases
- None

## Description
(Kaspersky) While monitoring the network traffic of our own corporate Wi-Fi network using the Kaspersky Unified Monitoring and Analysis Platform (KUMA), we discovered a previously unknown mobile APT campaign targeting iOS devices. The targets are infected using zero-click exploits via the iMessage platform, and the malware runs with root privileges, gaining complete control over the device and user data. We are calling this campaign “Operation Triangulation”.

This is an ongoing investigation, the amount of material we collected is substantial and will take time to analyze. Given the complexity of the attack, we are confident that we are not the only target, and invite everyone to join the research.

## Motivation
- Information theft and espionage

## Known Tools
- [TriangleDB](../tools/triangledb.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[TriangleDB](../tools/triangledb.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://securelist.com/trng-2023/
- https://securelist.com/operation-triangulation/109842/
- https://securelist.com/find-the-triangulation-utility/109867/
- https://securelist.com/triangulation-validators-modules/110847/
- https://securelist.com/operation-triangulation-catching-wild-triangle/110916/
- https://securelist.com/operation-triangulation-the-last-hardware-mystery/111669/

## Graph Relationships
- USES -> tool: `triangledb`
- OPERATES_IN -> country: `unknown`

