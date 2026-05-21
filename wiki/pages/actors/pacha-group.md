# Pacha Group

## Aliases
- None

## Description
(Intezer) Antd is a miner found in the wild on September 18, 2018. Recently we discovered that the authors from Antd are actively delivering newer campaigns deploying a broad number of components, most of them completely undetected and operating within compromised third party Linux servers. Furthermore, we have observed that some of the techniques implemented by this group are unconventional, and there is an element of sophistication to them. We believe the authors behind this malware are from Chinese origin. We have labeled the undetected Linux.Antd variants, Linux.GreedyAntd and classified the threat actor as Pacha Group.

## Motivation
- Financial gain

## Known Tools
- [XMRig](../tools/xmrig.md) (used by 3 threat actors)
- [Antd](../tools/antd.md) (used by 1 threat actors)
- [DDG](../tools/ddg.md) (used by 1 threat actors)
- [Korkerds](../tools/korkerds.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[XMRig](../tools/xmrig.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [APT 4, Maverick Panda, Wisp Team](../actors/apt-4-maverick-panda-wisp-team.md)
  - [APT 41](../actors/apt-41.md)
- **[Antd](../tools/antd.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DDG](../tools/ddg.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Korkerds](../tools/korkerds.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-09', 'activity': 'Intezer has evidence dating back to September 2018 which shows Pacha Group has been using a cryptomining malware that has gone undetected on other engines.\nhttps://www.intezer.com/blog-pacha-group-deploying-undetected-cryptojacking-campaigns/'}
- {'date': '2019-05', 'activity': 'Pacha Group Competing against {{Rocke, Iron Group}} Group for Cryptocurrency Mining Foothold on the Cloud\nhttps://www.intezer.com/blog-technical-analysis-cryptocurrency-mining-war-on-the-cloud/'}

## Countries
- China

## Sectors
- None

## References
- https://www.intezer.com/blog-technical-analysis-pacha-group/

## Graph Relationships
- USES -> tool: `antd`
- USES -> tool: `ddg`
- USES -> tool: `korkerds`
- USES -> tool: `xmrig`
- RELATED_TO -> operation: `date-2018-09-activity-intezer-has-evidence-dating-back-to-september-2018-which-show-f2b47858ece3`
- RELATED_TO -> operation: `date-2019-05-activity-pacha-group-competing-against-rocke-iron-group-group-for-cryp-bde86a50469d`
- OPERATES_IN -> country: `china`

