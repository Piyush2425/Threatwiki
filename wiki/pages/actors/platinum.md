# Platinum

## Aliases
- TwoForOne
- ATK 33
- G0068

## Description
(Microsoft) Platinum has been targeting its victims since at least as early as 2009, and may have been active for several years prior. Its activities are distinctly different not only from those typically seen in untargeted attacks, but from many targeted attacks as well. A large share of targeted attacks can be characterized as opportunistic: the activity group changes its target profiles and attack geographies based on geopolitical seasons, and may attack institutions all over the world. Like many such groups, Platinum seeks to steal sensitive intellectual property related to government interests, but its range of preferred targets is consistently limited to specific governmental organizations, defense institutes, intelligence agencies, diplomatic institutions, and telecommunication providers in South and Southeast Asia. The group’s persistent use of spear-phishing tactics (phishing attempts aimed at specific individuals) and access to previously undiscovered zero-day exploits have made it a highly resilient threat.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [adbupd](../tools/adbupd.md) (used by 1 threat actors)
- [AMTsol](../tools/amtsol.md) (used by 1 threat actors)
- [DvDupdate.dll](../tools/dvdupdate-dll.md) (used by 1 threat actors)
- [JPIN](../tools/jpin.md) (used by 1 threat actors)
- [psinstrc.ps1](../tools/psinstrc-ps1.md) (used by 1 threat actors)
- [RedPepper](../tools/redpepper.md) (used by 1 threat actors)
- [RedSalt](../tools/redsalt.md) (used by 1 threat actors)
- [Titanium](../tools/titanium.md) (used by 1 threat actors)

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
- **[adbupd](../tools/adbupd.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[AMTsol](../tools/amtsol.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DvDupdate.dll](../tools/dvdupdate-dll.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[JPIN](../tools/jpin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[psinstrc.ps1](../tools/psinstrc-ps1.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RedPepper](../tools/redpepper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RedSalt](../tools/redsalt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Titanium](../tools/titanium.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017', 'activity': 'Since the 2016 publication, Microsoft has come across an evolution of PLATINUM’s file-transfer tool, one that uses the Intel Active Management Technology (AMT) Serial-over-LAN (SOL) channel for communication. This channel works independently of the operating system (OS), rendering any communication over it invisible to firewall and network monitoring applications running on the host device. Until this incident, no malware had been discovered misusing the AMT SOL feature for communication.\nhttps://www.microsoft.com/security/blog/2017/06/07/platinum-continues-to-evolve-find-ways-to-maintain-invisibility'}
- {'date': '2017 Mid', 'activity': 'Operation “EasternRoppels”\nIn the middle of 2017, Kaspersky Lab experts discovered a new malicious threat that is believed to be related to the famous PLATINUM APT group, which had been widely regarded as inactive. They named the campaign ‘EasternRoppels’.\nhttps://aavar.org/avar2018/index.php/the-easternroppels-operation-platinum-group-is-back/\nhttps://securelist.com/platinum-is-back/91135/'}
- {'date': '2019-11', 'activity': 'During recent analysis we discovered Platinum using a new backdoor that we call Titanium (named after a password to one of the self-executable archives). Titanium is the final result of a sequence of dropping, downloading and installing stages.\nhttps://securelist.com/titanium-the-platinum-group-strikes-again/94961/'}

## Countries
- China

## Sectors
- Defense
- Financial
- Government
- Telecommunications
- Intelligence agencies

## References
- https://download.microsoft.com/download/2/2/5/225BFE3E-E1DE-4F5B-A77B-71200928D209/Platinum%20feature%20article%20-%20Targeted%20attacks%20in%20South%20and%20Southeast%20Asia%20April%202016.pdf
- https://www.fireeye.com/content/dam/fireeye-www/blog/pdfs/twoforonefinal.pdf
- https://en.wikipedia.org/wiki/PLATINUM_(cybercrime_group)

## Graph Relationships
- USES -> tool: `adbupd`
- USES -> tool: `amtsol`
- USES -> tool: `dvdupdate-dll`
- USES -> tool: `jpin`
- USES -> tool: `psinstrc-ps1`
- USES -> tool: `redpepper`
- USES -> tool: `redsalt`
- USES -> tool: `titanium`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2017-activity-since-the-2016-publication-microsoft-has-come-across-an-evolutio-bc511d7ea96d`
- RELATED_TO -> operation: `date-2017-mid-activity-operation-easternroppels-nin-the-middle-of-2017-kaspersky-la-d2898afc5cb7`
- RELATED_TO -> operation: `date-2019-11-activity-during-recent-analysis-we-discovered-platinum-using-a-new-bac-b415d2786690`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `intelligence-agencies`
- OPERATES_IN -> country: `china`

