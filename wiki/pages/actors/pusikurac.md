# Pusikurac

## Aliases
- None

## Description
(Morphisec) A new, highly sophisticated campaign that delivers the Orcus Remote Access Trojan is hitting victims in ongoing, targeted attacks. Morphisec identified the campaign after receiving notifications from its advanced prevention solution at several deployment sites. (Morphisec’s Moving Target Defense technology immediately stopped the threat.) The attack uses multiple advanced evasive techniques to bypass security tools. In a successful attack, the Orcus RAT can steal browser cookies and passwords, launch server stress tests (DDoS attacks), disable the webcam activity light, record microphone input, spoof file extensions, log keystrokes and more.

The forensic data captured by Morphisec from the attack showed a high correlation to additional samples in the wild, indicating a single threat actor is behind multiple campaigns, including this one.

This threat actor specifically focuses on information stealing and .NET evasion. Based on unique strings in the malware, we have dubbed the actor PUSIKURAC. Before executing the attacks, PUSIKURAC registers domains through FreeDns services. It also utilizes legitimate free text storage services like paste, signs its executables, heavily misuses commercial .NET packers and embeds payloads within video files and images.

## Motivation
- Information theft and espionage

## Known Tools
- [Orcus RAT](../tools/orcus-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Orcus RAT](../tools/orcus-rat.md)**: used by **1** threat actors.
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
- https://blog.morphisec.com/new-campaign-delivering-orcus-rat

## Graph Relationships
- USES -> tool: `orcus-rat`
- OPERATES_IN -> country: `unknown`

