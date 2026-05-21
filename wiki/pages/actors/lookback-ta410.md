# LookBack, TA410

## Aliases
- LookBack
- TA410
- Witchetty
- LookingFrog
- FlowingFrog

## Description
(Proofpoint) Between July 19 and July 25, 2019, several spear phishing emails were identified targeting three US companies in the utilities sector. The phishing emails appeared to impersonate a US-based engineering licensing board with emails originating from what appears to be an actor-controlled domain, nceess[.]com. Nceess[.]com is believed to be an impersonation of a domain owned by the US National Council of Examiners for Engineering and Surveying. The emails contain a malicious Microsoft Word attachment that uses macros to install and run malware that Proofpoint researchers have dubbed “LookBack.” This malware consists of a remote access Trojan (RAT) module and a proxy mechanism used for command and control (C&C) communication.  We believe this may be the work of a state-sponsored APT actor based on overlaps with historical campaigns and macros utilized. The utilization of this distinct delivery methodology coupled with unique LookBack malware highlights the continuing threats posed by sophisticated adversaries to utilities systems and critical infrastructure providers.

Proofpoint found similarities in malware delivery with {{Stone Panda, APT 10, menuPass}}, but those may have been false flags.

## Motivation
- Information theft and espionage

## Known Tools
- [FlowCloud](../tools/flowcloud.md) (used by 1 threat actors)
- [GUP Proxy Tool](../tools/gup-proxy-tool.md) (used by 1 threat actors)
- [SodomMain](../tools/sodommain.md) (used by 1 threat actors)
- [SodomNormal](../tools/sodomnormal.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FlowCloud](../tools/flowcloud.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GUP Proxy Tool](../tools/gup-proxy-tool.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SodomMain](../tools/sodommain.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SodomNormal](../tools/sodomnormal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-07', 'activity': 'At the same time as the LookBack campaigns, Proofpoint researchers identified a new, additional malware family named FlowCloud that was also being delivered to U.S. utilities providers.\nhttps://www.proofpoint.com/us/blog/threat-insight/ta410-group-behind-lookback-attacks-against-us-utilities-sector-returns-new'}
- {'date': '2019-08', 'activity': 'LookBack Forges Ahead: Continued Targeting of the United States’ Utilities Sector Reveals Additional Adversary TTPs\nhttps://www.proofpoint.com/us/threat-insight/post/lookback-forges-ahead-continued-targeting-united-states-utilities-sector-reveals'}
- {'date': '2022-02', 'activity': 'Witchetty: Group Uses Updated Toolset in Attacks on Governments in Middle East\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/witchetty-steganography-espionage'}

## Countries
- [Unknown]

## Sectors
- Energy
- Utilities

## References
- https://www.proofpoint.com/us/threat-insight/post/lookback-malware-targets-united-states-utilities-sector-phishing-attacks
- https://www.welivesecurity.com/2022/04/27/lookback-ta410-umbrella-cyberespionage-ttps-activity/

## Graph Relationships
- USES -> tool: `flowcloud`
- USES -> tool: `gup-proxy-tool`
- USES -> tool: `sodommain`
- USES -> tool: `sodomnormal`
- RELATED_TO -> operation: `date-2019-07-activity-at-the-same-time-as-the-lookback-campaigns-proofpoint-researc-1b41d0565f10`
- RELATED_TO -> operation: `date-2019-08-activity-lookback-forges-ahead-continued-targeting-of-the-united-state-123ea0c9c8b4`
- RELATED_TO -> operation: `date-2022-02-activity-witchetty-group-uses-updated-toolset-in-attacks-on-government-d2fa969102dd`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `utilities`
- OPERATES_IN -> country: `unknown`

