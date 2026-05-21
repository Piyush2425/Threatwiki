# RedEcho

## Aliases
- None

## Description
(Recorded Future) Since early 2020, Recorded Future’s Insikt Group observed a large increase in suspected targeted intrusion activity against Indian organizations from Chinese state-sponsored groups. From mid-2020 onwards, Recorded Future’s midpoint collection revealed a steep rise in the use of infrastructure tracked as AXIOMATICASYMPTOTE, which encompasses ShadowPad command and control (C2) servers, to target a large swathe of India’s power sector. 10 distinct Indian power sector organizations, including 4 of the 5 Regional Load Despatch Centres (RLDC) responsible for operation of the power grid through balancing electricity supply and demand, have been identified as targets in a concerted campaign against India’s critical infrastructure. Other targets identified included 2 Indian seaports.

Using a combination of proactive adversary infrastructure detections, domain analysis, and Recorded Future Network Traffic Analysis, we have determined that a subset of these AXIOMATICASYMPTOTE servers share some common infrastructure tactics, techniques, and procedures (TTPs) with several previously reported Chinese state-sponsored groups, including {{APT 41}} and {{Tonto Team, HartBeat, Karma Panda}}.

Despite some overlaps with previous groups, Insikt Group does not currently believe there is enough evidence to firmly attribute the activity in this particular campaign to an existing public group and therefore continue to track it as a closely related but distinct activity group, RedEcho.

Also see {{TAG-38}}.

## Motivation
- Information theft and espionage

## Known Tools
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)

## Threat Actor Interconnection Index
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - [RedHotel, TAG-22](../actors/redhotel-tag-22.md)
  - +5 more groups

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Energy
- Maritime and Shipbuilding

## References
- https://go.recordedfuture.com/redecho-insikt-group-report
- https://therecord.media/redecho-group-parks-domains-after-public-exposure/

## Graph Relationships
- USES -> tool: `shadowpad-winnti`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `maritime-and-shipbuilding`
- OPERATES_IN -> country: `china`

