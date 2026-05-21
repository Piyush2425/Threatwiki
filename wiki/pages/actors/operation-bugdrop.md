# Operation BugDrop

## Aliases
- None

## Description
(CyberX) CyberX has discovered a new, large-scale cyber-reconnaissance operation targeting a broad range of targets in the Ukraine. Because it eavesdrops on sensitive conversations by remotely controlling PC microphones – in order to surreptitiously “bug” its targets – and uses Dropbox to store exfiltrated data, CyberX has named it “Operation BugDrop.”

CyberX has confirmed at least 70 victims successfully targeted by the operation in a range of sectors including critical infrastructure, media, and scientific research. The operation seeks to capture a range of sensitive information from its targets including audio recordings of conversations, screen shots, documents and passwords. Unlike video recordings, which are often blocked by users simply placing tape over the camera lens, it is virtually impossible to block your computer’s microphone without physically accessing and disabling the PC hardware.

## Motivation
- Information theft and espionage

## Known Tools
- [Dropbox](../tools/dropbox.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Dropbox](../tools/dropbox.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [IndigoZebra](../actors/indigozebra.md)

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Engineering
- Oil and gas
- Media
- Research

## References
- https://cyberx-labs.com/blog/operation-bugdrop-cyberx-discovers-large-scale-cyber-reconnaissance-operation/

## Graph Relationships
- USES -> tool: `dropbox`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `media`
- TARGETS -> sector: `research`
- OPERATES_IN -> country: `russia`

