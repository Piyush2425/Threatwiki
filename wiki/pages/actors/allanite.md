# Allanite

## Aliases
- Palmetto Fusion
- G1000

## Description
(Dragos) Allanite accesses business and industrial control (ICS) networks, conducts reconnaissance, and gathers intelligence in United States and United Kingdom electric utility sectors. Dragos assesses with moderate confidence that Allanite operators continue to maintain ICS network access to: (1) understand the operational environment necessary to develop disruptive capabilities, (2) have ready access from which to disrupt electric utilities.

Allanite uses email phishing campaigns and compromised websites called watering holes to steal credentials and gain access to target networks, including collecting and distributing screenshots of industrial control systems. Allanite operations limit themselves to information gathering and have not demonstrated any disruptive or damaging capabilities.

Allanite conducts malware-less operations primarily leveraging legitimate and available tools in the Windows operating system.

## Motivation
- Information theft and espionage

## Known Tools
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [Inveigh](../tools/inveigh.md) (used by 2 threat actors)
- [powershell-scripts](../tools/powershell-scripts.md) (used by 1 threat actors)
- [SecreetsDump](../tools/secreetsdump.md) (used by 1 threat actors)
- [THC Hydra](../tools/thc-hydra.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - +22 more groups
- **[Inveigh](../tools/inveigh.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
- **[powershell-scripts](../tools/powershell-scripts.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SecreetsDump](../tools/secreetsdump.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[THC Hydra](../tools/thc-hydra.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Energy

## References
- https://dragos.com/resource/allanite/

## Graph Relationships
- USES -> tool: `inveigh`
- USES -> tool: `psexec`
- USES -> tool: `secreetsdump`
- USES -> tool: `thc-hydra`
- USES -> tool: `powershell-scripts`
- TARGETS -> sector: `energy`
- OPERATES_IN -> country: `unknown`

