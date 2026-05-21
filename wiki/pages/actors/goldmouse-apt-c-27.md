# Goldmouse, APT-C-27

## Aliases
- Goldmouse
- Golden Rat
- APT-C-27
- ATK 80

## Description
A subgroup of {{Syrian Electronic Army (SEA), Deadeye Jackal}}.

(Qihoo 360) On March 17, 2019, 360 Threat Intelligence Center captured a target attack sample against the Middle East by exploiting WinRAR vulnerability (CVE-2018-20250), and it seems that the attack is carried out by the Goldmouse APT group (APT-C-27). There is a decoy Word document inside the archive regarding terrorist attacks to lure the victim into decompressing. When the archive gets decompressed on the vulnerable computer, the embedded njRAT backdoor (Telegram Desktop.exe) will be extracted to the startup folder and then triggered into execution if the victim restarts the computer or performs re-login. After that, the attacker is capable to control the compromised device.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [a-winrar-exploit](../tools/a-winrar-exploit.md) (used by 1 threat actors)
- [GoldenRAT](../tools/goldenrat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - +13 more groups
- **[a-winrar-exploit](../tools/a-winrar-exploit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GoldenRAT](../tools/goldenrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Syria

## Sectors
- None

## References
- https://ti.360.net/blog/articles/apt-c-27-(goldmouse):-suspected-target-attack-against-the-middle-east-with-winrar-exploit-en/
- https://blog.360totalsecurity.com/en/the-sample-analysis-of-apt-c-27s-recent-attack/
- http://blogs.360.cn/post/SEA_role_influence_cyberattacks.html

## Graph Relationships
- USES -> tool: `goldenrat`
- USES -> tool: `njrat`
- USES -> tool: `a-winrar-exploit`
- OPERATES_IN -> country: `syria`

