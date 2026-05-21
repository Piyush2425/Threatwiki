# RedGolf

## Aliases
- None

## Description
(Recorded Future) Recorded Future’s Insikt Group has identified a large cluster of new operational infrastructure associated with use of the custom Windows and Linux backdoor KEYPLUG. We attribute this activity to a threat activity group tracked as RedGolf, which is highly likely to be a Chinese state-sponsored group.

RedGolf closely overlaps with threat activity reported in open sources under the aliases {{APT 41}}/{{Barium}} and has likely carried out state-sponsored espionage activity in parallel with financially motivated operations for personal gain from at least 2014 onward. A 2020 US Department of Justice indictment states that a RedGolf-associated threat actor boasted of connections to the Chinese Ministry of State Security (MSS); the indicted actors were also linked to the Chengdu-based company Chengdu 404 Network Technology (成都市肆零肆网络科技有限公司).

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [KEYPLUG](../tools/keyplug.md) (used by 2 threat actors)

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
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
- **[KEYPLUG](../tools/keyplug.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Aviation
- Automotive
- Education
- Government
- IT
- Media
- religious organizations

## References
- https://go.recordedfuture.com/hubfs/reports/cta-2023-0330.pdf

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `keyplug`
- USES -> tool: `plugx`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- TARGETS -> sector: `religious-organizations`
- OPERATES_IN -> country: `china`

