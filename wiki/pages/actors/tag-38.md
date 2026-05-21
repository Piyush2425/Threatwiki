# TAG-38

## Aliases
- None

## Description
(Recorded Future) In recent months, we observed likely network intrusions targeting at least 7 Indian State Load Despatch Centres (SLDCs) responsible for carrying out real-time operations for grid control and electricity dispatch within these respective states. Notably, this targeting has been geographically concentrated, with the identified SLDCs located in North India, in proximity to the disputed India-China border in Ladakh. One of these SLDCs was also targeted in previous RedEcho activity. This latest set of intrusions, however, is composed of an almost entirely different set of victim organizations. In addition to the targeting of power grid assets, we also identified the compromise of a national emergency response system and the Indian subsidiary of a multinational logistics company by the same threat activity group. To achieve this, the group likely compromised and co-opted internet-facing DVR/IP camera devices for command and control (C2) of Shadowpad malware infections, as well as use of the open source tool FastReverseProxy (FRP).

Despite a partial troop disengagement between India and China from February 2021, the prolonged targeting of Indian critical infrastructure continues to raise concerns over pre-positioning activity being conducted by Chinese adversaries. While this latest activity displays targeting and capability consistencies with previously identified {{RedEcho}} activity, there are also some notable distinctions. At this time, we have not identified technical evidence allowing us to attribute it to RedEcho, and we are currently clustering this latest activity under the temporary group name Threat Activity Group 38 (TAG-38).

## Motivation
- Information theft and espionage

## Known Tools
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [FRP](../tools/frp.md) (used by 9 threat actors)

## Threat Actor Interconnection Index
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - +5 more groups
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [ToddyCat](../actors/toddycat.md)
  - [Volt Typhoon](../actors/volt-typhoon.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Energy

## References
- https://www.recordedfuture.com/continued-targeting-of-indian-power-grid-assets/
- https://go.recordedfuture.com/hubfs/reports/ta-2022-0406.pdf

## Graph Relationships
- USES -> tool: `frp`
- USES -> tool: `shadowpad-winnti`
- TARGETS -> sector: `energy`
- OPERATES_IN -> country: `china`

