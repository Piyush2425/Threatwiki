# Dust Storm

## Aliases
- G0031

## Description
(Cylance) Very little public information was available throughout 2010 on this threat, despite the group’s primary backdoor gaining some level of prominence in targeted Asian attacks. This may be explained by the group’s early reliance on Dynamic DNS domains for their command and control (C2) infrastructure, as well as their use of public RATs like Poison Ivy and Gh0st RAT for second-stage implants.

It wasn’t until June 2011 that Operation Dust Storm started to garner some notoriety from a series of attacks which leveraged an unpatched Internet Explorer 8 vulnerability, CVE-2011-1255, to gain a foothold into victim networks. In these attacks, a link to the exploit was sent via a spear phishing email from a purported Chinese student seeking advice or asking the target a question following a presentation.

As to other documented cases, the attacker started interacting with the infected machine within minutes of compromise to begin manual network and host enumeration.

In October 2011, the group attempted to take advantage of the ongoing Libyan crisis at the time and phish the news cycle regarding Muammar Gaddafi’s death on October 20, 2011. It appears that in addition to some US defense targets, this campaign was also directed at a Uyghur mailing list. This time, the group used a specially crafted malicious Windows Help (.hlp) file, which exploited CVE-2010-1885.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [MiS-Type](../tools/mis-type.md) (used by 2 threat actors)
- [Misdat](../tools/misdat.md) (used by 1 threat actors)
- [S-Type](../tools/s-type.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - +16 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups
- **[MiS-Type](../tools/mis-type.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[Misdat](../tools/misdat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[S-Type](../tools/s-type.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Energy
- Oil and gas
- Uyghurs

## References
- https://www.cylance.com/content/dam/cylance/pdfs/reports/Op_Dust_Storm_Report.pdf
- https://www.symantec.com/connect/blogs/inside-back-door-attack

## Graph Relationships
- USES -> tool: `gh0st-rat`
- USES -> tool: `misdat`
- USES -> tool: `mis-type`
- USES -> tool: `poison-ivy`
- USES -> tool: `s-type`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `uyghurs`
- OPERATES_IN -> country: `china`

