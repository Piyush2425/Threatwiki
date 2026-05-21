# Yingmob

## Aliases
- None

## Description
(Check Point) Check Point Mobile Threat Prevention has detected a new, unknown mobile malware that targeted two customer Android devices belonging to employees at a large financial services institution. Mobile Threat Prevention identified the threat automatically by detecting exploitation attempts while examining the malware in the MTP emulators.

The infection was remediated after the system notified the devices owners and the system administrators. The infection vector was a drive-by download attack, and the Check Points Threat-Cloud indicates some adult content sites served the malicious payload.

Called HummingBad, this malware establishes a persistent rootkit with the objective to generate fraudulent ad revenue for its perpetrator, similar to the Brain Test app discovered by Check Point earlier this year. In addition, HummingBad installs fraudulent apps to increase the revenue stream for the fraudster.

## Motivation
- Financial gain

## Known Tools
- [DroidPlugin](../tools/droidplugin.md) (used by 1 threat actors)
- [Eomobi](../tools/eomobi.md) (used by 1 threat actors)
- [HummingBad](../tools/hummingbad.md) (used by 1 threat actors)
- [HummingWhale](../tools/hummingwhale.md) (used by 1 threat actors)
- [Yispecter](../tools/yispecter.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DroidPlugin](../tools/droidplugin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Eomobi](../tools/eomobi.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[HummingBad](../tools/hummingbad.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[HummingWhale](../tools/hummingwhale.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Yispecter](../tools/yispecter.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-01', 'activity': 'A Whale of a Tale: HummingBad Returns\nhttps://blog.checkpoint.com/2017/01/23/hummingbad-returns/'}

## Countries
- China

## Sectors
- None

## References
- https://blog.checkpoint.com/2016/02/04/hummingbad-a-persistent-mobile-chain-attack/
- http://blog.checkpoint.com/wp-content/uploads/2016/07/HummingBad-Research-report_FINAL-62916.pdf

## Graph Relationships
- USES -> tool: `droidplugin`
- USES -> tool: `eomobi`
- USES -> tool: `hummingbad`
- USES -> tool: `hummingwhale`
- USES -> tool: `yispecter`
- RELATED_TO -> operation: `date-2017-01-activity-a-whale-of-a-tale-hummingbad-returns-nhttps-blog-checkpoint-c-cfd4a1a2aad3`
- OPERATES_IN -> country: `china`

