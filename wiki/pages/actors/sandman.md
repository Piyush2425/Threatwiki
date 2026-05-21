# Sandman

## Aliases
- None

## Description
(SentinelLabs) In collaboration with QGroup GmbH, SentinelLabs observed over August 2023 a threat activity cluster targeting the telecommunication sector. The activities have been conducted by a threat actor of unknown origin using a novel modular backdoor based on the LuaJIT platform. We dub this threat actor and the backdoor Sandman and LuaDream in reference to what we suspect to be the backdoor’s internal name – DreamLand client.

The activities we observed are characterized by strategic lateral movement to specific targeted workstations and minimal engagement, suggesting a deliberate approach aimed at achieving the set objectives while minimizing the risk of detection.

## Motivation
- Information theft and espionage

## Known Tools
- [LuaDream](../tools/luadream.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[LuaDream](../tools/luadream.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Telecommunications

## References
- https://www.sentinelone.com/labs/sandman-apt-a-mystery-group-targeting-telcos-with-a-luajit-toolkit/
- https://www.sentinelone.com/labs/sandman-apt-china-based-adversaries-embrace-lua/

## Graph Relationships
- USES -> tool: `luadream`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

