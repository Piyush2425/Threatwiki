# GhostNet, Snooping Dragon

## Aliases
- GhostNet
- Snooping Dragon

## Description
(Information Warfare Monitor) Cyber espionage is an issue whose time has come. In this second report from the Information Warfare Monitor, we lay out the findings of a 10-month investigation of alleged Chinese cyber spying against Tibetan institutions.  The investigation, consisting of fieldwork, technical scouting, and laboratory analysis, discovered a lot more. The investigation ultimately uncovered a network of over 1,295 infected hosts in 103 countries. Up to 30% of the infected hosts are considered high-value targets and include computers located at ministries of foreign affairs, embassies, international organizations, news media, and NGOs. The Tibetan computer systems we manually investigated, and from which our investigations began, were conclusively compromised by multiple infections that gave attackers unprecedented access to potentially sensitive information.

(UCAM) Attacks on the Dalai Lama’s Private Office
The OHHDL started to suspect it was under surveillance while setting up meetings be-tween His Holiness and foreign dignitaries. They sent an email invitation on behalf of His Holiness to a foreign diplomat, but before they could follow it up with a courtesy telephone call, the diplomat’s office was contacted by the Chinese government and warned not to go ahead with the meeting. The Tibetans wondered whether a computer compromise might be the explanation; they called ONI Asia who called us. (Until May 2008, the first author was employed on a studentship funded by the OpenNet Initiative and the second author was a principal investigator for ONI.)

Also see {{Shadow Network}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Gh0stnet](../tools/gh0stnet.md) (used by 1 threat actors)
- [TOM-Skype](../tools/tom-skype.md) (used by 1 threat actors)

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
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[Gh0stnet](../tools/gh0stnet.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TOM-Skype](../tools/tom-skype.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Embassies
- Financial
- Government
- Media
- NGOs

## References
- http://www.nartv.org/mirror/ghostnet.pdf
- https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-746.pdf
- https://en.wikipedia.org/wiki/GhostNet

## Graph Relationships
- USES -> tool: `gh0stnet`
- USES -> tool: `gh0st-rat`
- USES -> tool: `tom-skype`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `ngos`
- OPERATES_IN -> country: `china`

