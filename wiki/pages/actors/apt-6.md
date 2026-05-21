# APT 6

## Aliases
- 1.php Group

## Description
(Kaspersky) The FBI issued a rare bulletin admitting that a group named Advanced Persistent Threat 6 (APT6) hacked into US government computer systems as far back as 2011 and for years stole sensitive data.

The FBI alert was issued in February and went largely unnoticed. Nearly a month later, security experts are now shining a bright light on the alert and the mysterious group behind the attack.

“This is a rare alert and a little late, but one that is welcomed by all security vendors as it offers a chance to mitigate their customers and also collaborate further in what appears to be an ongoing FBI investigation,” said Deepen Desai, director of security research at the security firm Zscaler in an email to Threatpost.

Details regarding the actual attack and what government systems were infected are scant. Government officials said they knew the initial attack occurred in 2011, but are unaware of who specifically is behind the attacks.

“Given the nature of malware payload involved and the duration of this compromise being unnoticed – the scope of lateral movement inside the compromised network is very high possibly exposing all the critical systems,” Deepen said.

## Motivation
- Information theft and espionage

## Known Tools
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)

## Threat Actor Interconnection Index
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government

## References
- https://threatpost.com/fbi-quietly-admits-to-multi-year-apt-attack-sensitive-data-stolen/117267/

## Graph Relationships
- USES -> tool: `poison-ivy`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

