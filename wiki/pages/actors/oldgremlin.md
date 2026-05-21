# OldGremlin

## Aliases
- None

## Description
(Group-IB) Group-IB Threat Intelligence team recently tracked a successful attack conducted on a Russian medical company by OldGremlin, a new criminal group. The threat actor encrypted the company's entire corporate network and demanded a $50,000 ransom. It is common knowledge that Russian hackers have an unspoken rule about not working within Russia and post-Soviet countries. Yet OldGremlin, made up of Russian speakers, is actively attacking Russian companies: banks, industrial enterprises, medical organizations, software developers… According to Group-IB expert estimations, since the spring OldGremlin has conducted at least seven phishing campaigns. The hackers have impersonated the self-regulatory organization Mikrofinansirovaniye i Razvitiye (SRO MiR); a Russian metallurgical holding company; the Belarusian plant Minsk Tractor Works; a dental clinic; and the media holding company RBC.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [TinyCryptor](../tools/tinycryptor.md) (used by 1 threat actors)
- [TinyNode](../tools/tinynode.md) (used by 1 threat actors)
- [TinyPosh](../tools/tinyposh.md) (used by 1 threat actors)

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
- **[TinyCryptor](../tools/tinycryptor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TinyNode](../tools/tinynode.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TinyPosh](../tools/tinyposh.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021-02', 'activity': 'Old Gremlins, new methods\nhttps://blog.group-ib.com/oldgremlin_comeback'}

## Countries
- Russia

## Sectors
- Financial
- Healthcare
- Media

## References
- https://www.group-ib.com/blog/oldgremlin
- https://www.group-ib.com/media-center/press-releases/oldgremlin-2022/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `tinycryptor`
- USES -> tool: `tinynode`
- USES -> tool: `tinyposh`
- RELATED_TO -> operation: `date-2021-02-activity-old-gremlins-new-methods-nhttps-blog-group-ib-com-oldgremlin-comeback`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `russia`

