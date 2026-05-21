# ShroudedSnooper

## Aliases
- None

## Description
(Talos) This specific cluster of implants involving HTTPSnoop and PipeSnoop and associated tactics, techniques, and procedures (TTPs) do not match a known group that Talos tracks. We are therefore attributing this activity to a distinct intrusion set we’re calling “ShroudedSnooper.”

## Motivation
- Information theft and espionage

## Known Tools
- [HTTPSnoop](../tools/httpsnoop.md) (used by 1 threat actors)
- [PipeSnoop](../tools/pipesnoop.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[HTTPSnoop](../tools/httpsnoop.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PipeSnoop](../tools/pipesnoop.md)**: used by **1** threat actors.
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
- https://blog.talosintelligence.com/introducing-shrouded-snooper/

## Graph Relationships
- USES -> tool: `httpsnoop`
- USES -> tool: `pipesnoop`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

