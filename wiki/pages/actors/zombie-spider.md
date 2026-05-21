# Zombie Spider

## Aliases
- None

## Description
(CrowdStrike) The primary threat actor, who was tracked by CrowdStrike as Zombie Spider, rose to prominence in the criminal underground under the moniker Peter Severa. The individual behind this handle is Peter Yuryevich LEVASHOV who was arrested in Spain when the final version of Kelihos was taken over in April 2017, and who recently pleaded guilty to operating the botnet for criminal purposes.

For several years, pump-and-dump stock scams, dating ruses, credential phishing, money mule recruitment and rogue online pharmacy advertisements were the most common spam themes. In 2017, however, Kelihos was frequently used to spread other malware such as LuminosityLink, Zyklon HTTP, Neutrino, Nymaim, Gozi/ISFB, Panda Zeus, Kronos, and TrickBot. It was also observed spreading ransomware families including Shade, Cerber, and FileCrypt2.

Kelihos has been observed to distribute TrickBot ({{Wizard Spider, Gold Blackburn}}) and Zeus Panda ({{Bamboo Spider, TA544}}).

## Motivation
- Financial gain

## Known Tools
- [Kelihos](../tools/kelihos.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Kelihos](../tools/kelihos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-02', 'activity': 'Kelihos Spreads via USB Drives\nhttps://www.securityweek.com/kelihos-spreads-usb-drives'}

## Countries
- Russia

## Sectors
- None

## References
- https://www.crowdstrike.com/blog/inside-the-takedown-of-zombie-spider-and-the-kelihos-botnet/
- https://www.crowdstrike.com/blog/farewell-to-kelihos-and-zombie-spider/
- https://en.wikipedia.org/wiki/Kelihos_botnet

## Graph Relationships
- USES -> tool: `kelihos`
- RELATED_TO -> operation: `date-2017-02-activity-kelihos-spreads-via-usb-drives-nhttps-www-securityweek-com-ke-837559fec00e`
- OPERATES_IN -> country: `russia`

