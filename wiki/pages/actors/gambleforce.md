# GambleForce

## Aliases
- None

## Description
(Group-IB) In mid-September 2023, during routine monitoring of adversary infrastructure, Group-IB’s Threat Intelligence unit identified a command and control (C&C) server that was hosting several tools. Notably, none were custom-made. The entire toolset was based on publicly available open-source instruments used for pentesting purposes. After examining the toolset in more detail, it became clear that the tools were most likely associated with a threat actor executing one of the oldest attack methods: SQL injections.

While delving deeper into the malicious infrastructure, Group-IB researchers identified the threat actor’s first targets, predominantly linked to the gambling industry. This prompted the Threat Intelligence unit to name the threat actor GambleForce (tracked under the name EagleStrike GambleForce in Group-IB’s Threat Intelligence Platform). Since it appeared in September 2023, GambleForce has targeted more than 20 websites (government, gambling, retail, and travel) in Australia, China, Indonesia, the Philippines, India, South Korea, Thailand, and Brazil.

Despite using very basic attack methods, the threat actor has managed to successfully attack six companies in Australia (travel), Indonesia (travel, retail), the Philippines (government), and South Korea (gambling), which shows just how vulnerable many organizations are against rudimentary but clearly dangerous SQL injection attacks.

In some instances, the attackers stopped after performing reconnaissance. In other cases, they successfully extracted user databases containing logins and hashed passwords, along with lists of tables from accessible databases. Rather than looking for specific data, the threat actor attempts to exfiltrate any available piece of information within targeted databases, such as hashed and plain text user credentials. What the group does with the stolen data remains unknown so far.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [sqlmap](../tools/sqlmap.md) (used by 3 threat actors)
- [Dirsearch](../tools/dirsearch.md) (used by 2 threat actors)
- [redis-rogue-getshell](../tools/redis-rogue-getshell.md) (used by 1 threat actors)
- [Tinyproxy](../tools/tinyproxy.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[sqlmap](../tools/sqlmap.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[Dirsearch](../tools/dirsearch.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
- **[redis-rogue-getshell](../tools/redis-rogue-getshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tinyproxy](../tools/tinyproxy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Casinos and Gambling
- Government
- Hospitality
- Retail

## References
- https://www.group-ib.com/blog/gambleforce-gang/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `dirsearch`
- USES -> tool: `redis-rogue-getshell`
- USES -> tool: `sqlmap`
- USES -> tool: `tinyproxy`
- TARGETS -> sector: `casinos-and-gambling`
- TARGETS -> sector: `government`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `china`

