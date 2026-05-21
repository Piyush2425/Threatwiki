# Elephant Beetle

## Aliases
- TG2003

## Description
(Sygnia) For the past two years, Sygnia’s Incident Response (IR) team has been tracking a financially motivated threat group targeting and infiltrating organizations from the finance and commerce sector in Latin America.
The attack is relentless in its ingenious simplicity serving as an ideal tactic to hide in plain sight, without any need to develop exploits.
Using an arsenal of over 80 unique tools & scripts, the group executes its attacks patiently over long periods of time, blending in with the target’s environment and going completely undetected while it quietly liberates organizations of exorbitant amounts of money. We are dubbing this group – Elephant Beetle.
Elephant Beetle seems to primarily focus on the Latin American market, but that doesn’t mean that organizations that are not based there are safe. Sygnia’s IR team discovered and responded to an incident at a U.S. based company with an operations branch in Latin America. As such, both regional and global organizations should be on their guard.
The group is highly proficient with Java based attacks and, in many cases, target legacy Java applications running on Linux-based machines as the means for initial entry to the network. Not only that, the group even deploys their own complete Java Web Application on the victim machine to do their bidding while the machine also runs the intentional application.
This report is a technical play-by-play of the Elephant Beetle attack as detected, observed and mitigated by Sygnia’s IR team. Elephant Beetle resembles the group tracked by Mandiant as {{FIN13}}.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [reGeorg](../tools/regeorg.md) (used by 8 threat actors)
- [jsp File browser](../tools/jsp-file-browser.md) (used by 2 threat actors)
- [JSPSPY](../tools/jspspy.md) (used by 2 threat actors)
- [MiniWebCmdShell](../tools/miniwebcmdshell.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[reGeorg](../tools/regeorg.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Dalbit](../actors/dalbit.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Iridium](../actors/iridium.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Worok](../actors/worok.md)
- **[jsp File browser](../tools/jsp-file-browser.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TaskMasters](../actors/taskmasters.md)
- **[JSPSPY](../tools/jspspy.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
- **[MiniWebCmdShell](../tools/miniwebcmdshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Financial

## References
- https://f.hubspotusercontent30.net/hubfs/8776530/Sygnia- Elephant Beetle_Jan2022.pdf

## Graph Relationships
- USES -> tool: `jsp-file-browser`
- USES -> tool: `jspspy`
- USES -> tool: `miniwebcmdshell`
- USES -> tool: `regeorg`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `unknown`

