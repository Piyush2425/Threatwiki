# XDSpy

## Aliases
- None

## Description
(ESET) Rare is the APT group that goes largely undetected for nine years, but XDSpy is just that; a previously undocumented espionage group that has been active since 2011. It has attracted very little public attention, with the exception of an advisory from the Belarusian CERT in February 2020. In the interim, the group compromised many government agencies and private companies in Eastern Europe and the Balkans.

In this paper, we present our analysis of this nine-year-long espionage campaign, active since 2011, but which apparently went dark in February 2020.

With its primary purpose seemingly being cyber espionage, this group stole documents and other sensitive files, such as victims’ mailboxes. These outcomes were achieved through the use of the XDSpy malware ecosystem, composed of at least seven components: XDDown, XDRecon, XDList, XDMonitor, XDUpload, XDLoc and XDPass. As our research has not uncovered links with any previously known APT groups, we have attributed this malware toolset to a previously unknown group.

## Motivation
- Information theft and espionage

## Known Tools
- [MailPassView](../tools/mailpassview.md) (used by 3 threat actors)
- [Network Password Recovery](../tools/network-password-recovery.md) (used by 3 threat actors)
- [ChromePass](../tools/chromepass.md) (used by 2 threat actors)
- [IE PassView](../tools/ie-passview.md) (used by 1 threat actors)
- [OperaPassView](../tools/operapassview.md) (used by 1 threat actors)
- [PasswordFox](../tools/passwordfox.md) (used by 1 threat actors)
- [Protected Storage PassView](../tools/protected-storage-passview.md) (used by 1 threat actors)
- [XDDown](../tools/xddown.md) (used by 1 threat actors)
- [XDList](../tools/xdlist.md) (used by 1 threat actors)
- [XDLoc](../tools/xdloc.md) (used by 1 threat actors)
- [XDMonitor](../tools/xdmonitor.md) (used by 1 threat actors)
- [XDPass](../tools/xdpass.md) (used by 1 threat actors)
- [XDRecon](../tools/xdrecon.md) (used by 1 threat actors)
- [XDUpload](../tools/xdupload.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[MailPassView](../tools/mailpassview.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Evilnum](../actors/evilnum.md)
  - [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
- **[Network Password Recovery](../tools/network-password-recovery.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
  - [Traveling Spider](../actors/traveling-spider.md)
- **[ChromePass](../tools/chromepass.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
- **[IE PassView](../tools/ie-passview.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[OperaPassView](../tools/operapassview.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PasswordFox](../tools/passwordfox.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Protected Storage PassView](../tools/protected-storage-passview.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDDown](../tools/xddown.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDList](../tools/xdlist.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDLoc](../tools/xdloc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDMonitor](../tools/xdmonitor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDPass](../tools/xdpass.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDRecon](../tools/xdrecon.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[XDUpload](../tools/xdupload.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-07', 'activity': 'Russia, Moldova targeted by obscure hacking group in new cyberespionage campaign\nhttps://therecord.media/russia-moldova-cyberespionage-campaign'}

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://vblocalhost.com/uploads/VB2020-Faou-Labelle.pdf
- https://www.welivesecurity.com/2020/10/02/xdspy-stealing-government-secrets-since-2011/
- https://therecord.media/xdspy-hackers-target-russian-military-industrial-companies

## Graph Relationships
- USES -> tool: `chromepass`
- USES -> tool: `ie-passview`
- USES -> tool: `mailpassview`
- USES -> tool: `network-password-recovery`
- USES -> tool: `operapassview`
- USES -> tool: `passwordfox`
- USES -> tool: `protected-storage-passview`
- USES -> tool: `xddown`
- USES -> tool: `xdlist`
- USES -> tool: `xdloc`
- USES -> tool: `xdmonitor`
- USES -> tool: `xdpass`
- USES -> tool: `xdrecon`
- USES -> tool: `xdupload`
- RELATED_TO -> operation: `date-2024-07-activity-russia-moldova-targeted-by-obscure-hacking-group-in-new-cyber-0724653c30a4`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

