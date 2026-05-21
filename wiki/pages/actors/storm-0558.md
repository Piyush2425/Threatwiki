# Storm-0558

## Aliases
- Antique Typhoon

## Description
(Microsoft) Historically, this threat actor has displayed an interest in targeting media companies, think tanks, and telecommunications equipment and service providers. The objective of most Storm-0558 campaigns is to obtain unauthorized access to email accounts belonging to employees of targeted organizations. Storm-0558 pursues this objective through credential harvesting, phishing campaigns, and OAuth token attacks. This threat actor has displayed an interest in OAuth applications, token theft, and token replay against Microsoft accounts since at least August 2021. Storm-0558 operates with a high degree of technical tradecraft and operational security. The actors are keenly aware of the target’s environment, logging policies, authentication requirements, policies, and procedures. Storm-0558’s tooling and reconnaissance activity suggests the actor is technically adept, well resourced, and has an in-depth understanding of many authentication techniques and applications.

While we have discovered some minimal overlaps with other Chinese groups such as Violet Typhoon ({{APT 31, Judgment Panda, Zirconium}}), we maintain high confidence that Storm-0558 operates as its own distinct group.

## Motivation
- Information theft and espionage

## Known Tools
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)

## Threat Actor Interconnection Index
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - +11 more groups

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Government
- Media
- Telecommunications
- Think Tanks
- individuals connected to Taiwan and Uyghur geopolitical interests

## References
- https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/
- https://www.wiz.io/blog/storm-0558-compromised-microsoft-key-enables-authentication-of-countless-micr
- https://msrc.microsoft.com/blog/2023/09/results-of-major-technical-investigations-for-storm-0558-key-acquisition/
- https://www.bleepingcomputer.com/news/security/microsoft-breach-led-to-theft-of-60-000-us-state-dept-emails/

## Graph Relationships
- USES -> tool: `china-chopper`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `think-tanks`
- TARGETS -> sector: `individuals-connected-to-taiwan-and-uyghur-geopolitical-interests`
- OPERATES_IN -> country: `china`

