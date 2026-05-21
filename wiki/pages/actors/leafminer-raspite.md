# Leafminer, Raspite

## Aliases
- Leafminer
- Raspite
- Flash Kitten
- G0077

## Description
(Symantec) Symantec has uncovered the operations of a threat actor named Leafminer that is targeting a broad list of government organizations and business verticals in various regions in the Middle East since at least early 2017. The group tends to adapt publicly available techniques and tools for their attacks and experiments with published proof-of-concept exploits. Leafminer attempts to infiltrate target networks through various means of intrusion: watering hole websites, vulnerability scans of network services on the internet, and brute-force/dictionary login attempts. The actor’s post-compromise toolkit suggests that the group is looking for email data, files, and database servers on compromised target systems.

(Dragos) Analysis of Raspite tactics, techniques, and procedures (TTPs) indicate the group has been active in some form since early- to mid-2017. Raspite targeting includes entities in the US, Middle East, Europe, and East Asia. Operations against electric utility organizations appear limited to the US at this time.

Raspite leverages strategic website compromise to gain initial access to target networks. Raspite uses the same methodology as {{Berserk Bear, Dragonfly 2.0}} and {{Allanite}} in embedding a link to a resource to prompt an SMB connection, from which it harvests Windows credentials. The group then deploys install scripts for a malicious service to beacon back to Raspite –controlled infrastructure, allowing the adversary to remotely access the victim machine.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [Imecab](../tools/imecab.md) (used by 1 threat actors)
- [PhpSpy](../tools/phpspy.md) (used by 1 threat actors)
- [Sorgu](../tools/sorgu.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[Imecab](../tools/imecab.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PhpSpy](../tools/phpspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sorgu](../tools/sorgu.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- Energy
- Financial
- Government
- Transportation

## References
- https://www.symantec.com/blogs/threat-intelligence/leafminer-espionage-middle-east
- https://dragos.com/resource/raspite/

## Graph Relationships
- USES -> tool: `imecab`
- USES -> tool: `lazagne`
- USES -> tool: `mimikatz`
- USES -> tool: `phpspy`
- USES -> tool: `sorgu`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `iran`

