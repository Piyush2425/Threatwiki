# Night Dragon

## Aliases
- G0014

## Description
(McAfee) Starting in November 2009, coordinated covert and targeted cyberattacks have been conducted against global oil, energy, and petrochemical companies. These attacks have involved social engineering, spear-phishing attacks, exploitation of Microsoft Windows operating systems vulnerabilities, Microsoft Active Directory compromises, and the use of remote administration tools (RATs) in targeting and harvesting sensitive competitive proprietary operations and project-financing information with regard to oil and gas field bids and operations.

Attackers using several locations in China have leveraged C&C servers on purchased hosted services in the United States and compromised servers in the Netherlands to wage attacks against global oil, gas, and petrochemical companies, as well as individuals and executives in Kazakhstan, Taiwan, Greece, and the United States to acquire proprietary and highly confidential information. The primary operational technique used by the attackers comprised a variety of hacker tools, including privately developed and customized RAT tools that provided complete remote administration capabilities to the attacker. RATs provide functions similar to Citrix or Microsoft Windows Terminal Services, allowing a remote individual to completely control the affected system. To deploy these tools, attackers first compromised perimeter security controls, through SQL-injection exploits of extranet web servers, as well as targeted spear-phishing attacks of mobile worker laptops, and compromising corporate VPN accounts to penetrate the targeted company’s defensive architectures (DMZs and firewalls) and conduct reconnaissance of targeted companies’ networked computers.

Night Dragon may be related to {{APT 18, Dynamite Panda, Wekby}}.

## Motivation
- Information theft and espionage

## Known Tools
- [ASPXSpy](../tools/aspxspy.md) (used by 10 threat actors)
- [gsecdump](../tools/gsecdump.md) (used by 7 threat actors)
- [Cain & Abel](../tools/cain-abel.md) (used by 2 threat actors)
- [zwShell](../tools/zwshell.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ASPXSpy](../tools/aspxspy.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Agrius](../actors/agrius.md)
  - [APT 41](../actors/apt-41.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[gsecdump](../tools/gsecdump.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [PittyTiger, Pitty Panda](../actors/pittytiger-pitty-panda.md)
  - [Suckfly](../actors/suckfly.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[Cain & Abel](../tools/cain-abel.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
- **[zwShell](../tools/zwshell.md)**: used by **1** threat actors.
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
- Petrochemical

## References
- https://securingtomorrow.mcafee.com/wp-content/uploads/2011/02/McAfee_NightDragon_wp_draft_to_customersv1-1.pdf

## Graph Relationships
- USES -> tool: `aspxspy`
- USES -> tool: `cain-abel`
- USES -> tool: `gsecdump`
- USES -> tool: `zwshell`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `petrochemical`
- OPERATES_IN -> country: `china`

