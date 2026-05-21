# APT 16, SVCMONDR

## Aliases
- APT 16
- SVCMONDR
- G0023

## Description
(FireEye) Between November 26, 2015, and December 1, 2015, known and suspected China-based APT groups launched several spear-phishing attacks targeting Japanese and Taiwanese organizations in the high-tech, government services, media and financial services industries. Each campaign delivered a malicious Microsoft Word document exploiting the aforementioned EPS dict copy use-after-free vulnerability, and the local Windows privilege escalation vulnerability CVE-2015-1701. The successful exploitation of both vulnerabilities led to the delivery of either a downloader that we refer to as IRONHALO, or a backdoor that we refer to as ELMER.

## Motivation
- Information theft and espionage

## Known Tools
- [ELMER](../tools/elmer.md) (used by 1 threat actors)
- [IRONHALO](../tools/ironhalo.md) (used by 1 threat actors)
- [SVCMONDR](../tools/svcmondr.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ELMER](../tools/elmer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IRONHALO](../tools/ironhalo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SVCMONDR](../tools/svcmondr.md)**: used by **1** threat actors.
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
- Government
- High-Tech
- Media

## References
- https://securelist.com/cve-2015-2545-overview-of-current-threats/74828/
- https://www.fireeye.com/blog/threat-research/2015/12/the-eps-awakens-part-two.html

## Graph Relationships
- USES -> tool: `elmer`
- USES -> tool: `ironhalo`
- USES -> tool: `svcmondr`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `china`

