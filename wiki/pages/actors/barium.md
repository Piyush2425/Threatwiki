# Barium

## Aliases
- Pigfish
- Brass Typhoon
- Starchy Taurus

## Description
(Microsoft) Barium begins its attacks by cultivating relationships with potential victims—particularly those working in Business Development or Human Resources—on various social media platforms. Once Barium has established rapport, they spear-phish the victim using a variety of unsophisticated malware installation vectors, including malicious shortcut (.lnk) files with hidden payloads, compiled HTML help (.chm) files, or Microsoft Office documents containing macros or exploits. Initial intrusion stages feature the Win32/Barlaiy implant—notable for its use of social network profiles, collaborative document editing sites, and blogs for C&C. Later stages of the intrusions rely upon Winnti for persistent access. The majority of victims recorded to date have been in electronic gaming, multimedia, and Internet content industries, although occasional intrusions against technology companies have occurred.

Also see {{APT 41}} and {{RedGolf}}, which overlap with Barium.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Winnti](../tools/winnti.md) (used by 12 threat actors)
- [Barlaiy](../tools/barlaiy.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - [Bronze Starlight](../actors/bronze-starlight.md)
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
  - [Bookworm](../actors/bookworm.md)
  - +30 more groups
- **[Winnti](../tools/winnti.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Lead](../actors/lead.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [PassCV](../actors/passcv.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +3 more groups
- **[Barlaiy](../tools/barlaiy.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Media
- Online video game companies
- Technology

## References
- https://threatvector.cylance.com/en_us/home/digitally-signed-malware-targeting-gaming-companies.html

## Graph Relationships
- USES -> tool: `barlaiy`
- USES -> tool: `cobalt-strike`
- USES -> tool: `plugx`
- USES -> tool: `winnti`
- TARGETS -> sector: `media`
- TARGETS -> sector: `online-video-game-companies`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

