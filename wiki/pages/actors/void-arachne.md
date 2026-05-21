# Void Arachne

## Aliases
- Silver Fox

## Description
(Trend Micro) In early April, we discovered that a new threat actor group (which we call Void Arachne) was targeting Chinese-speaking users. Void Arachne’s campaign involves the use of malicious MSI files that contain legitimate software installer files for artificial intelligence (AI) software as well as other popular software. The malicious Winos payloads are bundled alongside nudifiers and deepfake pornography-generating AI software, voice-and-face-swapping AI software, zh-CN (Simplified Chinese) language packs, the simplified Chinese version of Google Chrome, and Chinese-marketed virtual private networks (VPNs), such as LetsVPN and QuickVPN. During the process of installation, a Winos backdoor is also installed, which could also lead to full system compromise.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0stCringe](../tools/gh0stcringe.md) (used by 1 threat actors)
- [HoldingHands RAT](../tools/holdinghands-rat.md) (used by 1 threat actors)
- [Winos](../tools/winos.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Gh0stCringe](../tools/gh0stcringe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[HoldingHands RAT](../tools/holdinghands-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Winos](../tools/winos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2025-06', 'activity': 'Threat Group Targets Companies in Taiwan\nhttps://www.fortinet.com/blog/threat-research/threat-group-targets-companies-in-taiwan\nhttps://somedieyoungzz.github.io/posts/silver-fox/'}

## Countries
- China

## Sectors
- None

## References
- https://www.trendmicro.com/en_us/research/24/f/behind-the-great-wall-void-arachne-targets-chinese-speaking-user.html
- https://www.forescout.com/blog/healthcare-malware-hunt-part-1-silver-fox-apt-targets-philips-dicom-viewers/
- https://www.darkreading.com/threat-intelligence/silver-fox-apt-espionage-cybercrime

## Graph Relationships
- USES -> tool: `gh0stcringe`
- USES -> tool: `holdinghands-rat`
- USES -> tool: `winos`
- RELATED_TO -> operation: `date-2025-06-activity-threat-group-targets-companies-in-taiwan-nhttps-www-fortinet-f65bc35ff605`
- OPERATES_IN -> country: `china`

