# Safe

## Aliases
- None

## Description
(Trend Micro) Whether considered advanced persistent threats (APTs) or malware-based espionage attacks, successful and long-term compromises of high-value organizations and enterprises worldwide by a consistent set of campaigns cannot be ignored. Because “noisier” campaigns are becoming increasingly well-known within the security community, new and smaller campaigns are beginning to emerge.

This research paper documents the operations of a campaign we refer to as “Safe,” based on the names of the malicious files used. It is an emerging and active targeted threat.

While we have yet to determine the campaign’s total number of victims, it appears that nearly 12,000 unique IP addresses spread over more than 100 countries were connected to two sets of command-and-control (C&C) infrastructures related to Safe. We also discovered that the average number of actual victims remained at 71 per day, with few if any changes from day to day. This indicates that the actual number of victims is far less than the number of unique IP addresses. Due to large concentrations of IP addresses within specific network blocks, it is likely that the number of victims is even smaller and that they have dynamically assigned IP addresses, which have been compromised for some time now.

## Motivation
- Information theft and espionage

## Known Tools
- [an-ms-office-0-day-exploit](../tools/an-ms-office-0-day-exploit.md) (used by 1 threat actors)
- [DebugView](../tools/debugview.md) (used by 1 threat actors)
- [LZ77](../tools/lz77.md) (used by 1 threat actors)
- [OpenDoc](../tools/opendoc.md) (used by 1 threat actors)
- [Safe](../tools/safe.md) (used by 1 threat actors)
- [TypeConfig](../tools/typeconfig.md) (used by 1 threat actors)
- [UPXShell](../tools/upxshell.md) (used by 1 threat actors)
- [UsbDoc](../tools/usbdoc.md) (used by 1 threat actors)
- [UsbExe](../tools/usbexe.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[an-ms-office-0-day-exploit](../tools/an-ms-office-0-day-exploit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DebugView](../tools/debugview.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LZ77](../tools/lz77.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OpenDoc](../tools/opendoc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Safe](../tools/safe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TypeConfig](../tools/typeconfig.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[UPXShell](../tools/upxshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[UsbDoc](../tools/usbdoc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[UsbExe](../tools/usbexe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Education
- Government
- Media
- NGOs
- Technology

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/hiding-in-plain-sight-a-new-apt-campaign/
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp-safe-a-targeted-threat.pdf

## Graph Relationships
- USES -> tool: `debugview`
- USES -> tool: `lz77`
- USES -> tool: `opendoc`
- USES -> tool: `safe`
- USES -> tool: `typeconfig`
- USES -> tool: `upxshell`
- USES -> tool: `usbdoc`
- USES -> tool: `usbexe`
- USES -> tool: `an-ms-office-0-day-exploit`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

