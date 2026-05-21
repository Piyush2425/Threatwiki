# AtlasCross

## Aliases
- None

## Description
(NSFOCUS) After an in-depth study of the attack process, NSFOCUS Security Labs found that this APT attacker is quite different from known attacker characteristics in terms of execution flow, attack technology stack, attack tools, implementation details, attack objectives, behavior tendency and other main attribution indicators. The technical level and cautious attitude shown by this attacker during this activity are also worthy of attention.

Therefore, NSFOCUS Security Labs identified the orchestrator of this event as a new attacker and named it AtlasCross.

NSFOCUS Security Labs validated the high-level threat attributes of AtlasCross in terms of development technology and attack strategy through an in-depth analysis of its attack metrics. At this current stage, AtlasCross has a relatively limited scope of activity, primarily focusing on targeted attacks against specific hosts within a network domain. However, the attack processes they employ are highly robust and mature. NSFOCUS Security Labs deduce that this attacker is highly likely to deploy this attack process into larger-scale network attack operations.

The organizational origin of the AtlasCross attacker cannot be determined.

## Motivation
- Information theft and espionage

## Known Tools
- [AtlasAgent](../tools/atlasagent.md) (used by 1 threat actors)
- [DangerAds](../tools/dangerads.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[AtlasAgent](../tools/atlasagent.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DangerAds](../tools/dangerads.md)**: used by **1** threat actors.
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
- http://nsfocusglobal.com/warning-newly-discovered-apt-attacker-atlascross-exploits-red-cross-blood-drive-phishing-for-cyberattack/

## Graph Relationships
- USES -> tool: `atlasagent`
- USES -> tool: `dangerads`
- OPERATES_IN -> country: `unknown`

