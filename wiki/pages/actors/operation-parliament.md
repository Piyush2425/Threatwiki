# Operation Parliament

## Aliases
- None

## Description
(Kaspersky) Based on our findings, we believe the attackers represent a previously unknown geopolitically motivated threat actor. The campaign started in 2017, with the attackers doing just enough to achieve their goals. They most likely have access to additional tools when needed and appear to have access to an elaborate database of contacts in sensitive organizations and personnel worldwide, especially of vulnerable and non-trained staff. The victim systems range from personal desktop or laptop systems to large servers with domain controller roles or similar. The nature of the targeted ministries varied, including those responsible for telecommunications, health, energy, justice, finance and so on.

Operation Parliament appears to be another symptom of escalating tensions in the Middle East region. The attackers have taken great care to stay under the radar, imitating another attack group in the region. They have been particularly careful to verify victim devices before proceeding with the infection, safeguarding their command and control servers. The targeting seems to have slowed down since the beginning of 2018, probably winding down when the desired data or access was obtained. The targeting of specific victims is unlike previously seen behavior in regional campaigns by Gaza Cybergang or Desert Falcons and points to an elaborate information-gathering exercise that was carried out before the attacks (physical and/or digital).

With deception and false flags increasingly being employed by threat actors, attribution is a hard and complicated task that requires solid evidence, especially in complex regions such as the Middle East.

An overlap has been found between Operation Parliament and {{Molerats, Extreme Jackal, Gaza Cybergang}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Remote CMD/PowerShell terminal](../tools/remote-cmd-powershell-terminal.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Remote CMD/PowerShell terminal](../tools/remote-cmd-powershell-terminal.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Defense
- Education
- Energy
- Financial
- Government
- Healthcare
- Media
- Research
- Shipping and Logistics
- Telecommunications
- Sports

## References
- https://securelist.com/operation-parliament-who-is-doing-what/85237/
- https://blog.talosintelligence.com/2018/02/targeted-attacks-in-middle-east.html

## Graph Relationships
- USES -> tool: `remote-cmd-powershell-terminal`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- TARGETS -> sector: `research`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `sports`
- OPERATES_IN -> country: `unknown`

