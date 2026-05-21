# APT 30, Override Panda

## Aliases
- APT 30
- Override Panda
- CTG-5326
- Bronze Geneva
- Bronze Sterling
- RADIUM
- Raspberry Typhoon
- G0013

## Description
APT 30 is a threat group suspected to be associated with the Chinese government. While {{Naikon, Lotus Panda}} shares some characteristics with APT 30, the two groups do not appear to be exact matches.

(FireEye) When our Singapore-based FireEye labs team examined malware aimed predominantly at entities in Southeast Asia and India, we suspected that we were peering into a regionally focused cyber espionage operation. The malware revealed a decade-long operation focused on targets—government and commercial—who hold key political, economic, and military information about the region. This group, who we call APT30, stands out not only for their sustained activity and regional focus, but also for their continued success despite maintaining relatively consistent tools, tactics, and infrastructure since at least 2005.

Based on our knowledge of APT30’s targeting activity and tools, their objective appears to be data theft as opposed to financial gain. APT30 has not been observed to target victims or data that can be readily monetized (for example, credit card data, personally identifiable information, or bank transfer credentials). Instead, their tools include functionality that allows them to identify and steal documents, including what appears to be an interest in documents that may be stored on air-gapped networks.

The group expresses a distinct interest in organizations and governments associated with ASEAN, particularly so around the time of official ASEAN meetings.

Many of APT30’s decoy documents use topics related to Southeast Asia, India, border areas, and broader security and diplomatic issues. Decoy documents attached to spear phishing emails are frequently indicators of intended targeting because threat actors generally tailor these emails to entice their intended targets —who typically work on related issues—to click on the attachments and infect themselves.

In addition to APT30’s Southeast Asia and India focus, we’ve observed APT30 target journalists reporting on issues traditionally considered to be focal points for the Chinese Communist Party’s sense of legitimacy, such as corruption, the economy, and human rights. In China, the Communist Party has the ultimate authority over the government. China-based threat groups have targeted journalists before; we believe they often do so to get a better understanding on developing stories to anticipate unfavorable coverage and better position themselves to shape public messaging.

## Motivation
- Information theft and espionage

## Known Tools
- [BackBend](../tools/backbend.md) (used by 2 threat actors)
- [Backspace](../tools/backspace.md) (used by 2 threat actors)
- [Creamsicle](../tools/creamsicle.md) (used by 2 threat actors)
- [Flashflood](../tools/flashflood.md) (used by 2 threat actors)
- [Gemcutter](../tools/gemcutter.md) (used by 2 threat actors)
- [Milkmaid](../tools/milkmaid.md) (used by 2 threat actors)
- [NetEagle](../tools/neteagle.md) (used by 2 threat actors)
- [Orangeade](../tools/orangeade.md) (used by 2 threat actors)
- [Shipshape](../tools/shipshape.md) (used by 2 threat actors)
- [Spaceship](../tools/spaceship.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[BackBend](../tools/backbend.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Backspace](../tools/backspace.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Creamsicle](../tools/creamsicle.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Flashflood](../tools/flashflood.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Gemcutter](../tools/gemcutter.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Milkmaid](../tools/milkmaid.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[NetEagle](../tools/neteagle.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Orangeade](../tools/orangeade.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Shipshape](../tools/shipshape.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
- **[Spaceship](../tools/spaceship.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Government

## References
- https://www2.fireeye.com/rs/fireye/images/rpt-apt30.pdf

## Graph Relationships
- USES -> tool: `backbend`
- USES -> tool: `backspace`
- USES -> tool: `creamsicle`
- USES -> tool: `flashflood`
- USES -> tool: `gemcutter`
- USES -> tool: `milkmaid`
- USES -> tool: `neteagle`
- USES -> tool: `orangeade`
- USES -> tool: `shipshape`
- USES -> tool: `spaceship`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

