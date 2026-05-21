# Lead

## Aliases
- TG-3279
- Casper

## Description
(Microsoft) In the past few years, Lead’s victims have included:
• Multinational, multi-industry companies involved in the manufacture of textiles, chemicals, and electronics
• Pharmaceutical companies
• A company in the chemical industry
• University faculty specializing in aeronautical engineering and research
• A company involved in the design and manufacture of motor vehicles
• A cybersecurity company focusing on protecting industrial control systems

During these intrusions, Lead’s objective was to steal sensitive data, including research materials, process documents, and project plans. Lead also steals code-signing certificates to sign its malware in subsequent attacks.

In most cases, Lead’s attacks do not feature any advanced exploit techniques. The group also does not make special effort to cultivate victims prior to an attack. Instead, the group often simply emails a Winnti installer to potential victims, relying on basic social engineering tactics to convince recipients to run the attached malware. In some other cases, Lead gains access to a target by brute-forcing remote access login credentials, performing SQL injection, or exploiting unpatched web servers, and then they copy the Winnti installer directly to compromised machines.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)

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
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PassCV](../actors/passcv.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +3 more groups

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Online video game companies
- Pharmaceutical
- Technology
- Telecommunications

## References
- https://www.microsoft.com/security/blog/2017/01/25/detecting-threat-actors-in-recent-german-industrial-attacks-with-windows-defender-atp/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `winnti`
- TARGETS -> sector: `online-video-game-companies`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

