# Hexane

## Aliases
- Lyceum
- Cobalt Lyceum
- Siamesekitten
- ATK 120
- Yellow Dev 9
- G1001

## Description
(Dragos) Dragos identified a new activity group targeting industrial control systems (ICS) related entities: Hexane. Dragos observed this group targeting oil and gas companies in the Middle East, including Kuwait as a primary operating region. Additionally, and unlike other activity groups Dragos tracks, Hexane also targeted telecommunication providers in the greater Middle East, Central Asia, and Africa, potentially as a stepping stone to network-focused man-in-the-middle and related attacks.

The threat actor shows similarities with other groups such as {{APT 33, Elfin, Magnallium}} and {{OilRig, APT 34, Helix Kitten, Chrysene}}, both active since at least 2017 and involved in attacks on oil and gas companies. Anyway, experts pointed out that the Hexane group has differed TTPs and has its own arsenal.

## Motivation
- Information theft and espionage

## Known Tools
- [DanBot](../tools/danbot.md) (used by 1 threat actors)
- [DanDrop](../tools/dandrop.md) (used by 1 threat actors)
- [Decrypt-RDCMan.ps1](../tools/decrypt-rdcman-ps1.md) (used by 1 threat actors)
- [Get-LAPSP.ps1](../tools/get-lapsp-ps1.md) (used by 1 threat actors)
- [kl.ps1](../tools/kl-ps1.md) (used by 1 threat actors)
- [Marlin](../tools/marlin.md) (used by 1 threat actors)
- [Milan](../tools/milan.md) (used by 1 threat actors)
- [Shark](../tools/shark.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[DanBot](../tools/danbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DanDrop](../tools/dandrop.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Decrypt-RDCMan.ps1](../tools/decrypt-rdcman-ps1.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Get-LAPSP.ps1](../tools/get-lapsp-ps1.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[kl.ps1](../tools/kl-ps1.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Marlin](../tools/marlin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Milan](../tools/milan.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Shark](../tools/shark.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-05', 'activity': 'New Iranian Espionage Campaign By “Siamesekitten” – Lyceum\nhttps://www.clearskysec.com/siamesekitten/'}
- {'date': '2021', 'activity': 'In 2021, we have been able to identify a new cluster of the group’s activity, focused on two entities in Tunisia\nhttps://securelist.com/lyceum-group-reborn/104586/'}
- {'date': '2021-07', 'activity': 'Who are latest targets of cyber group Lyceum?\nhttps://www.accenture.com/us-en/blogs/cyber-defense/iran-based-lyceum-campaigns'}
- {'date': '2021-09', 'activity': 'Operation “Out to Sea”\nOilRig was particularly active in September – December 2021, iterating on a campaign we are calling Out to Sea. OilRig operators have been developing and deploying iterative improvements to the DanBot backdoor, with Shark, Milan, and Marlin, an ESET exclusive.\nhttps://www.welivesecurity.com/wp-content/uploads/2022/02/eset_threat_report_t32021.pdf'}
- {'date': '2022-03', 'activity': 'Mid March, an Israeli energy company received an email with the subject “Russian war crimes in Ukraine”.\nhttps://research.checkpoint.com/2022/state-sponsored-attack-groups-capitalise-on-russia-ukraine-war-for-cyber-espionage/'}
- {'date': '2022-06', 'activity': 'Lyceum .NET DNS Backdoor\nhttps://www.zscaler.com/blogs/security-research/lyceum-net-dns-backdoor'}
- {'date': '2022-06', 'activity': 'ClearSky discovered a new malware associated with the Iranian SiameseKitten (Lyceum) group with medium-high confidence.\nhttps://www.clearskysec.com/wp-content/uploads/2022/06/Lyceum-suicide-drone-23.6.pdf'}

## Countries
- Iran

## Sectors
- Energy
- Oil and gas
- Telecommunications

## References
- https://dragos.com/resource/hexane/
- https://www.secureworks.com/blog/lyceum-takes-center-stage-in-middle-east-campaign

## Graph Relationships
- USES -> tool: `danbot`
- USES -> tool: `dandrop`
- USES -> tool: `decrypt-rdcman-ps1`
- USES -> tool: `get-lapsp-ps1`
- USES -> tool: `marlin`
- USES -> tool: `milan`
- USES -> tool: `kl-ps1`
- USES -> tool: `shark`
- RELATED_TO -> operation: `date-2021-05-activity-new-iranian-espionage-campaign-by-siamesekitten-lyceum-nhttps-8444c424dd3e`
- RELATED_TO -> operation: `date-2021-activity-in-2021-we-have-been-able-to-identify-a-new-cluster-of-the-group-5b0c83e83fed`
- RELATED_TO -> operation: `date-2021-07-activity-who-are-latest-targets-of-cyber-group-lyceum-nhttps-www-accen-74eb5d41fbd8`
- RELATED_TO -> operation: `date-2021-09-activity-operation-out-to-sea-noilrig-was-particularly-active-in-septe-87505419601f`
- RELATED_TO -> operation: `date-2022-03-activity-mid-march-an-israeli-energy-company-received-an-email-with-th-24ecc12ee44c`
- RELATED_TO -> operation: `date-2022-06-activity-lyceum-net-dns-backdoor-nhttps-www-zscaler-com-blogs-security-0af4dfad8bcf`
- RELATED_TO -> operation: `date-2022-06-activity-clearsky-discovered-a-new-malware-associated-with-the-iranian-33d8cf4d0734`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `iran`

