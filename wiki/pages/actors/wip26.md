# WIP26

## Aliases
- None

## Description
(SentinelLabs) In collaboration with QGroup GmbH, SentinelLabs is monitoring a threat activity we track as WIP26. The threat actor behind WIP26 has been targeting telecommunication providers in the Middle East. WIP26 is characterized by the abuse of public Cloud infrastructure – Microsoft 365 Mail, Microsoft Azure, Google Firebase, and Dropbox – for malware delivery, data exfiltration, and C2 purposes.

The WIP26 activity is initiated by precision targeting of employees through WhatsApp messages that contain Dropbox links to a malware loader. Tricking employees into downloading and executing the loader ultimately leads to the deployment of backdoors that leverage Microsoft 365 Mail and Google Firebase instances as C2 servers. We refer to these backdoors as CMD365 and CMDEmber, respectively. The main functionality of CMD365 and CMDEmber is to execute attacker-provided system commands using the Windows command interpreter.

## Motivation
- Information theft and espionage

## Known Tools
- [CMD365](../tools/cmd365.md) (used by 1 threat actors)
- [CMDEmber](../tools/cmdember.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[CMD365](../tools/cmd365.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CMDEmber](../tools/cmdember.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Telecommunications

## References
- https://www.sentinelone.com/labs/wip26-espionage-threat-actors-abuse-cloud-infrastructure-in-targeted-telco-attacks/

## Graph Relationships
- USES -> tool: `cmd365`
- USES -> tool: `cmdember`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

