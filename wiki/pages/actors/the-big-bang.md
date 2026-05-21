# The Big Bang

## Aliases
- None

## Description
(Talos) Talos continuously monitors malicious emails campaigns. We identified one specific spear phishing campaign launched against targets within Palestine, and specifically against Palestinian law enforcement agencies. This campaign started in April 2017, using a spear phishing campaign to deliver the MICROPSIA payload in order to remotely control infected systems. Although this technique is not new, it remains an effective technique for attackers.

The malware itself was developed in Delphi; in this article, we describe the features and the network communication to the command and control server used by the attackers. The threat actor has chosen to reference TV show characters and include German language words within the attack. Most significantly, the attacker has appeared to have used genuine documents stolen from Palestinian sources as well as a controversial music video as part of the attack.

(Check Point) While the APT has gone through significant upgrades over the past year, the conductors of these campaigns maintained evident fingerprints, both in the delivery methods and malware development conventions. These unique traces assisted us in correlating the current wave to past attacks, and may also have some resemblance to attacks related to the {{Molerats, Extreme Jackal, Gaza Cybergang}} APT group.

## Motivation
- Information theft and espionage

## Known Tools
- [Micropsia](../tools/micropsia.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[Micropsia](../tools/micropsia.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Desert Falcons](../actors/desert-falcons.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Law enforcement
- others

## References
- https://blog.talosintelligence.com/2017/06/palestine-delphi.html
- https://research.checkpoint.com/2018/apt-attack-middle-east-big-bang/

## Graph Relationships
- USES -> tool: `micropsia`
- TARGETS -> sector: `law-enforcement`
- TARGETS -> sector: `others`
- OPERATES_IN -> country: `unknown`

