# Libyan Scorpions

## Aliases
- None

## Description
(Cyberkov) In the past weeks on 6 August 2016, Cyberkov Security Incident Response Team (CSIRT) received a numerous Android malwares operating in different areas in Libya especially in Tripoli and Benghazi.

The malware spreads very fast using Telegram messenger application in smartphones, targeting high-profile Libyan influential and political figures.

The malware first discovery was after a highly Libyan influential Telegram account compromised via webTelegram using IP address from Spain.

Analysis of this incident led us to believe that this operation and the group behind it which we call Libyan Scorpions is a malware operation in use since September 2015 and operated by a politically motivated group whose main objective is intelligence gathering, spying on influentials and political figures and operate an espionage campaign within Libya.

Also, the analysis of the incident led to the discovery of multiple malwares targeting Android and Windows machines.

Libyan Scorpions threat actors used a set of methods to hide and operate their malwares. They appear not to have highly technical skills but a good social engineering and phishing tricks. The threat actors are not particularly sophisticated, but it is well-understood that such attacks don’t need to be sophisticated in order to be effective.

## Motivation
- Information theft and espionage

## Known Tools
- [Benghazi.exe](../tools/benghazi-exe.md) (used by 1 threat actors)
- [Voice Massege.apk](../tools/voice-massege-apk.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Benghazi.exe](../tools/benghazi-exe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Voice Massege.apk](../tools/voice-massege-apk.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Libya

## Sectors
- Influencers and political figures

## References
- https://cyberkov.com/wp-content/uploads/2016/09/Hunting-Libyan-Scorpions-EN.pdf

## Graph Relationships
- USES -> tool: `voice-massege-apk`
- USES -> tool: `benghazi-exe`
- TARGETS -> sector: `influencers-and-political-figures`
- OPERATES_IN -> country: `libya`

