# Rancor

## Aliases
- Rancor Group
- Rancor Taurus
- G0075

## Description
(Palo Alto) Throughout 2017 and 2018 Unit 42 has been tracking and observing a series of highly targeted attacks focused in South East Asia, building on our research into the KHRAT Trojan. Based on the evidence, these attacks appear to be conducted by the same set of attackers using previously unknown malware families. In addition, these attacks appear to be highly targeted in their distribution of the malware used, as well as the targets chosen. Based on these factors, Unit 42 believes the attackers behind these attacks are conducting their campaigns for espionage purposes.

We believe this group is previously unidentified and therefore have we have dubbed it “Rancor”. The Rancor group’s attacks use two primary malware families which we describe in depth later in this blog and are naming DDKONG and PLAINTEE. DDKONG is used throughout the campaign and PLAINTEE appears to be new addition to these attackers’ toolkit.

Kaspersky found connections between this group and {{DragonOK}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [8.t Dropper](../tools/8-t-dropper.md) (used by 11 threat actors)
- [certutil](../tools/certutil.md) (used by 9 threat actors)
- [Derusbi](../tools/derusbi.md) (used by 7 threat actors)
- [KHRAT](../tools/khrat.md) (used by 2 threat actors)
- [DDKONG](../tools/ddkong.md) (used by 1 threat actors)
- [Dudell](../tools/dudell.md) (used by 1 threat actors)
- [ExDudell](../tools/exdudell.md) (used by 1 threat actors)
- [PLAINTEE](../tools/plaintee.md) (used by 1 threat actors)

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
- **[8.t Dropper](../tools/8-t-dropper.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [SharpPanda, Sharp Dragon](../actors/sharppanda-sharp-dragon.md)
  - [TA428](../actors/ta428.md)
  - [Tonto Team, HartBeat, Karma Panda](../actors/tonto-team-hartbeat-karma-panda.md)
  - +2 more groups
- **[certutil](../tools/certutil.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Pinchy Spider, Gold Southfield](../actors/pinchy-spider-gold-southfield.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - [UNC215](../actors/unc215.md)
- **[Derusbi](../tools/derusbi.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- **[KHRAT](../tools/khrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DragonOK](../actors/dragonok.md)
- **[DDKONG](../tools/ddkong.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Dudell](../tools/dudell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ExDudell](../tools/exdudell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PLAINTEE](../tools/plaintee.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government
- political entities

## References
- https://unit42.paloaltonetworks.com/unit42-rancor-targeted-attacks-south-east-asia-using-plaintee-ddkong-malware-families/
- https://research.checkpoint.com/2019/rancor-the-year-of-the-phish/
- https://unit42.paloaltonetworks.com/rancor-cyber-espionage-group-uses-new-custom-malware-to-attack-southeast-asia/

## Graph Relationships
- USES -> tool: `8-t-dropper`
- USES -> tool: `certutil`
- USES -> tool: `cobalt-strike`
- USES -> tool: `ddkong`
- USES -> tool: `derusbi`
- USES -> tool: `dudell`
- USES -> tool: `exdudell`
- USES -> tool: `khrat`
- USES -> tool: `plaintee`
- TARGETS -> sector: `government`
- TARGETS -> sector: `political-entities`
- OPERATES_IN -> country: `china`

