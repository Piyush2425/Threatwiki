# MalKamak

## Aliases
- Operation GhostShell

## Description
(Cybereason) In July 2021, the Cybereason Nocturnus and Incident Response Teams responded to Operation GhostShell, a highly-targeted cyber espionage campaign targeting the Aerospace and Telecommunications industries mainly in the Middle East, with additional victims in the U.S., Russia and Europe.
The Operation GhostShell campaign aims to steal sensitive information about critical assets, organizations’ infrastructure and technology. During the investigation, the Nocturnus Team uncovered a previously undocumented and stealthy RAT (Remote Access Trojan) dubbed ShellClient which was employed as the primary espionage tool.
The Nocturnus Team found evidence that the ShellClient RAT has been under ongoing development since at least 2018, with several iterations that introduced new functionalities, while it evaded antivirus tools and managed to remain undetected and publicly unknown.
Assessments as to the identity of the operators and authors of ShellClient resulted in the identification of a new Iranian threat actor dubbed MalKamak that has operated since at least 2018 and remained publicly unknown thus far. In addition, our research points out possible connections to other Iranian state-sponsored APT threat actors such as {{Chafer, APT 39}} and {{Agrius}} APT. However, we assess that MalKamak has distinct features that separate it from the other Iranian groups.

## Motivation
- Information theft and espionage

## Known Tools
- [WinRAR](../tools/winrar.md) (used by 12 threat actors)
- [SafetyKatz](../tools/safetykatz.md) (used by 2 threat actors)
- [PAExec](../tools/paexec.md) (used by 1 threat actors)
- [ShellClient](../tools/shellclient.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[WinRAR](../tools/winrar.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gallium](../actors/gallium.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Salt Typhoon, GhostEmperor](../actors/salt-typhoon-ghostemperor.md)
  - +3 more groups
- **[SafetyKatz](../tools/safetykatz.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
- **[PAExec](../tools/paexec.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ShellClient](../tools/shellclient.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- Aerospace
- Telecommunications

## References
- https://www.cybereason.com/blog/operation-ghostshell-novel-rat-targets-global-aerospace-and-telecoms-firms

## Graph Relationships
- USES -> tool: `paexec`
- USES -> tool: `safetykatz`
- USES -> tool: `shellclient`
- USES -> tool: `winrar`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `iran`

