# Earth Minotaur

## Aliases
- None

## Description
(Trend Micro) We believe that Earth Minotaur is an intrusion set which hasn’t been publicly reported. In the first report of MOONSHINE exploit kit in 2019, the threat actor using the toolkit was named {{Poison Carp, Evil Eye}}. While both used the MOONSHINE exploit kit and had similar targets, we did not find further connections between Earth Minotaur and POISON CARP. The backdoor DarkNimbus had been developed in 2018 but was not found in any of POISON CARP’s previous activity. Therefore, we categorized them as two different intrusion sets.

## Motivation
- Information theft and espionage

## Known Tools
- [MOONSHINE](../tools/moonshine.md) (used by 2 threat actors)
- [DarkNimbus](../tools/darknimbus.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[MOONSHINE](../tools/moonshine.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Poison Carp, Evil Eye](../actors/poison-carp-evil-eye.md)
- **[DarkNimbus](../tools/darknimbus.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Tibetan and Uyghur activists as well as those who are interested in their causes

## References
- https://www.trendmicro.com/en_us/research/24/l/earth-minotaur.html

## Graph Relationships
- USES -> tool: `darknimbus`
- USES -> tool: `moonshine`
- TARGETS -> sector: `tibetan-and-uyghur-activists-as-well-as-those-who-are-interested-in-their-causes`
- OPERATES_IN -> country: `china`

