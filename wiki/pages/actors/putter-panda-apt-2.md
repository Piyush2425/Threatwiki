# Putter Panda, APT 2

## Aliases
- Putter Panda
- TG-6952
- APT 2
- Group 36
- Sulphur
- SearchFire
- 4HCrew
- G0024

## Description
Putter Panda is the name of bad actor responsible for a series of cyberespionage operations originating in Shanghai, security experts linked its operation to the activity of the People’s Liberation Army 3rd General Staff Department 12th Bureau Unit 61486.

A fake yoga brochure was one of different emails used for a spear-phishing campaign conducted by the stealth Chinese cyber unit according an investigation conducted by researchers at the CrowdStrike security firm. Also in this case the experts believe that we are facing with a large scale cyberespionage campaign targeting government entities, contractors and research companies in Europe, USA and Japan.

The group has been operating since at least 2007 and appears very interested in research companies in the space and satellite industry, experts at CrowdStrike have collected evidence of a numerous attacks against these industries.

## Motivation
- Information theft and espionage

## Known Tools
- [3PARA RAT](../tools/3para-rat.md) (used by 1 threat actors)
- [4H RAT](../tools/4h-rat.md) (used by 1 threat actors)
- [httpclient](../tools/httpclient.md) (used by 1 threat actors)
- [MSUpdater](../tools/msupdater.md) (used by 1 threat actors)
- [pngdowner](../tools/pngdowner.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[3PARA RAT](../tools/3para-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[4H RAT](../tools/4h-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[httpclient](../tools/httpclient.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MSUpdater](../tools/msupdater.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[pngdowner](../tools/pngdowner.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Government
- Research
- Technology

## References
- https://cdn0.vox-cdn.com/assets/4589853/crowdstrike-intelligence-report-putter-panda.original.pdf
- https://en.wikipedia.org/wiki/PLA_Unit_61486

## Graph Relationships
- USES -> tool: `3para-rat`
- USES -> tool: `4h-rat`
- USES -> tool: `httpclient`
- USES -> tool: `msupdater`
- USES -> tool: `pngdowner`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `research`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

