# Operation Silent Skimmer

## Aliases
- None

## Description
(BlackBerry) BlackBerry has discovered a new campaign we’ve dubbed “Silent Skimmer,” involving a financially motivated threat actor targeting vulnerable online payment businesses in the APAC and NALA regions. The attacker compromises web servers, using vulnerabilities to gain initial access. The final payload deploys payment scraping mechanisms on compromised websites to extract sensitive financial data from users.

The campaign has been active for over a year, and targets diverse industries that host or create payment infrastructure, such as online businesses and Point of Sales (POS) providers. We have uncovered evidence suggesting the threat actor is proficient in the Chinese language, and operates predominantly in the Asia-Pacific (APAC) region.

## Motivation
- Financial crime

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [JuicyPotato](../tools/juicypotato.md) (used by 8 threat actors)
- [BadPotato](../tools/badpotato.md) (used by 7 threat actors)
- [Godzilla](../tools/godzilla.md) (used by 4 threat actors)
- [SweetPotato](../tools/sweetpotato.md) (used by 3 threat actors)
- [PowerShell RAT](../tools/powershell-rat.md) (used by 2 threat actors)
- [SharpToken](../tools/sharptoken.md) (used by 2 threat actors)
- [GodPotato](../tools/godpotato.md) (used by 1 threat actors)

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
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[JuicyPotato](../tools/juicypotato.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Volatile Cedar](../actors/volatile-cedar.md)
- **[BadPotato](../tools/badpotato.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Operation Harvest](../actors/operation-harvest.md)
- **[Godzilla](../tools/godzilla.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Earth Alux](../actors/earth-alux.md)
  - [TA554](../actors/ta554.md)
- **[SweetPotato](../tools/sweetpotato.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Dalbit](../actors/dalbit.md)
  - [Gelsemium](../actors/gelsemium.md)
- **[PowerShell RAT](../tools/powershell-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
- **[SharpToken](../tools/sharptoken.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DragonSpark](../actors/dragonspark.md)
- **[GodPotato](../tools/godpotato.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://blogs.blackberry.com/en/2023/09/silent-skimmer-online-payment-scraping-campaign-shifts-targets-from-apac-to-nala

## Graph Relationships
- USES -> tool: `badpotato`
- USES -> tool: `cobalt-strike`
- USES -> tool: `godpotato`
- USES -> tool: `godzilla`
- USES -> tool: `juicypotato`
- USES -> tool: `powershell-rat`
- USES -> tool: `sharptoken`
- USES -> tool: `sweetpotato`
- USES -> tool: `living-off-the-land`
- OPERATES_IN -> country: `unknown`

