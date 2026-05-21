# Earth Krahang

## Aliases
- None

## Description
(Trend Micro) Since early 2022, we have been monitoring an APT campaign that targets several government entities worldwide, with a strong focus in Southeast Asia, but also seen targeting Europe, America, and Africa. The threat actor exploits public-facing servers and sends spear phishing emails to deliver previously unseen backdoors.

Our research allowed us to identify the campaign’s multiple connections with a China-nexus threat actor we track as Earth Lusca. However, since the campaign employs independent infrastructure and unique backdoors, we believe it to be a separate intrusion set that we named Earth Krahang.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [DinodasRAT](../tools/dinodasrat.md) (used by 2 threat actors)
- [Reshell](../tools/reshell.md) (used by 2 threat actors)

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
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +5 more groups
- **[DinodasRAT](../tools/dinodasrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Jacana](../actors/operation-jacana.md)
- **[Reshell](../tools/reshell.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Gallium](../actors/gallium.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Education
- Financial
- Government
- Healthcare
- Hospitality
- IT
- Manufacturing
- Media
- NGOs
- Retail
- Shipping and Logistics
- Telecommunications

## References
- https://www.trendmicro.com/en_us/research/24/c/earth-krahang.html

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `dinodasrat`
- USES -> tool: `plugx`
- USES -> tool: `reshell`
- USES -> tool: `shadowpad-winnti`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `it`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

