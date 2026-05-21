# Cadet Blizzard

## Aliases
- DEV-0586
- Ruinous Ursa

## Description
(Microsoft) Microsoft assesses that Cadet Blizzard operations are associated with the Russian General Staff Main Intelligence Directorate (GRU) but are separate from other known and more established GRU-affiliated groups such as Forest Blizzard ({{Sofacy, APT 28, Fancy Bear, Sednit}}) and Seashell Blizzard ({{Sandworm Team, Iron Viking, Voodoo Bear}}). While Microsoft constantly tracks a number of activity groups with varying degrees of Russian government affiliation, the emergence of a novel GRU affiliated actor, particularly one which has conducted destructive cyber operations likely supporting broader military objectives in Ukraine, is a notable development in the Russian cyber threat landscape. A month before Russia invaded Ukraine, Cadet Blizzard foreshadowed future destructive activity when it created and deployed WhisperGate, a destructive capability that wipes Master Boot Records (MBRs), against Ukrainian government organizations. Cadet Blizzard is also linked to the defacements of several Ukrainian organization websites, as well as multiple operations, including the hack-and-leak forum known as “Free Civilian”.

Microsoft has tracked Cadet Blizzard since the deployment of WhisperGate in January 2022. We assess that they have been operational in some capacity since at least 2020 and continue to perform network operations through the present. Operationally consistent with the remit and assessed objectives of GRU-led operations throughout Russia’s invasion of Ukraine, Cadet Blizzard has engaged in focused destructive attacks, espionage, and information operations in regionally significant areas. Cadet Blizzard’s operations, though comparatively less prolific in both scale and scope to more established threat actors such as Seashell Blizzard, are structured to deliver impact and frequently run the risk of hampering continuity of network operations and exposing sensitive information through targeted hack-and-leak operations. Primary targeted sectors include government organizations and information technology providers in Ukraine, although organizations in Europe and Latin America have also been targeted.

## Motivation
- Information theft and espionage
- Sabotage and destruction

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [reGeorg](../tools/regeorg.md) (used by 8 threat actors)
- [netcat](../tools/netcat.md) (used by 4 threat actors)
- [GO Simple Tunnel](../tools/go-simple-tunnel.md) (used by 3 threat actors)
- [P0wnyshell](../tools/p0wnyshell.md) (used by 1 threat actors)
- [WhisperGate](../tools/whispergate.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[reGeorg](../tools/regeorg.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [Dalbit](../actors/dalbit.md)
  - [Elephant Beetle](../actors/elephant-beetle.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Iridium](../actors/iridium.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Worok](../actors/worok.md)
- **[netcat](../tools/netcat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Gallium](../actors/gallium.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
- **[GO Simple Tunnel](../tools/go-simple-tunnel.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Hydrochasma](../actors/hydrochasma.md)
- **[P0wnyshell](../tools/p0wnyshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[WhisperGate](../tools/whispergate.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-01', 'activity': 'Operation “Bleeding Bear”\nDestructive malware targeting Ukrainian organizations\nhttps://www.microsoft.com/security/blog/2022/01/15/destructive-malware-targeting-ukrainian-organizations/'}

## Countries
- Russia

## Sectors
- Government
- IT
- Law enforcement
- NGOs

## References
- https://www.microsoft.com/en-us/security/blog/2023/06/14/cadet-blizzard-emerges-as-a-novel-and-distinct-russian-threat-actor/

## Graph Relationships
- USES -> tool: `go-simple-tunnel`
- USES -> tool: `impacket`
- USES -> tool: `netcat`
- USES -> tool: `p0wnyshell`
- USES -> tool: `regeorg`
- USES -> tool: `whispergate`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2022-01-activity-operation-bleeding-bear-ndestructive-malware-targeting-ukrain-0303b03c582b`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `law-enforcement`
- TARGETS -> sector: `ngos`
- OPERATES_IN -> country: `russia`

