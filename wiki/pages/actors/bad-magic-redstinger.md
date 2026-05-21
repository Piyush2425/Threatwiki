# Bad Magic, RedStinger

## Aliases
- Bad Magic
- RedStinger
- CloudWizard

## Description
(Kaspersky) In October 2022, we identified an active infection of government, agriculture and transportation organizations located in the Donetsk, Lugansk, and Crimea regions. Although the initial vector of compromise is unclear, the details of the next stage imply the use of spear phishing or similar methods. The victims navigated to a URL pointing to a ZIP archive hosted on a malicious web server.

## Motivation
- Information theft and espionage

## Known Tools
- [CommonMagic](../tools/commonmagic.md) (used by 1 threat actors)
- [PowerMagic](../tools/powermagic.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[CommonMagic](../tools/commonmagic.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PowerMagic](../tools/powermagic.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2020', 'activity': 'Uncovering RedStinger - Undetected APT cyber operations in Eastern Europe since 2020\nhttps://www.malwarebytes.com/blog/threat-intelligence/2023/05/redstinger'}
- {'date': '2023-05', 'activity': 'CloudWizard APT: the bad magic story goes on\nhttps://securelist.com/cloudwizard-apt/109722/'}

## Countries
- [Unknown]

## Sectors
- Defense
- Food and Agriculture
- Government
- Transportation

## References
- https://securelist.com/bad-magic-apt/109087/

## Graph Relationships
- USES -> tool: `commonmagic`
- USES -> tool: `powermagic`
- RELATED_TO -> operation: `date-2020-activity-uncovering-redstinger-undetected-apt-cyber-operations-in-eastern-fa88b33ee23e`
- RELATED_TO -> operation: `date-2023-05-activity-cloudwizard-apt-the-bad-magic-story-goes-on-nhttps-securelist-678852dd09e5`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `government`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `unknown`

