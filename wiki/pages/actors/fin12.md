# FIN12

## Aliases
- None

## Description
(Mandiant) Today, Mandiant Intelligence is releasing a comprehensive report detailing FIN12, an aggressive, financially motivated threat actor behind prolific ransomware attacks since at least October 2018. FIN12 is unique among many tracked ransomware-focused actors today because they do not typically engage in multi-faceted extortion and have disproportionately impacted the healthcare sector. They are also the first FIN actor that we are promoting who specializes in a specific phase of the attack lifecycle—ransomware deployment—while relying on other threat actors for gaining initial access to victims. This specialization reflects the current ransomware ecosystem, which is comprised of various loosely affiliated actors partnering together, but not exclusively with one another.

## Motivation
- Financial crime
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [BazarBackdoor](../tools/bazarbackdoor.md) (used by 3 threat actors)
- [TrickBot](../tools/trickbot.md) (used by 2 threat actors)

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
- **[BazarBackdoor](../tools/bazarbackdoor.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [UNC1878](../actors/unc1878.md)
  - [Wizard Spider, Gold Blackburn](../actors/wizard-spider-gold-blackburn.md)
- **[TrickBot](../tools/trickbot.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Wizard Spider, Gold Blackburn](../actors/wizard-spider-gold-blackburn.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Education
- Financial
- Healthcare
- Manufacturing
- Technology

## References
- https://www.mandiant.com/resources/fin12-ransomware-intrusion-actor-pursuing-healthcare-targets
- https://www.mandiant.com/media/12596/download

## Graph Relationships
- USES -> tool: `bazarbackdoor`
- USES -> tool: `cobalt-strike`
- USES -> tool: `trickbot`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

