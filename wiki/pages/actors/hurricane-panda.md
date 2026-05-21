# Hurricane Panda

## Aliases
- None

## Description
(CrowdStrike) We have investigated their intrusions since 2013 and have been battling them nonstop over the last year at several large telecommunications and technology companies. The determination of this China-based adversary is truly impressive: they are like a dog with a bone.

Hurricane Panda’s preferred initial vector of compromise and persistence is a China Chopper webshell – a tiny and easily obfuscated 70 byte text file that consists of an ‘eval()’ command, which is then used to provide full command execution and file upload/download capabilities to the attackers. This script is typically uploaded to a web server via a SQL injection or WebDAV vulnerability, which is often trivial to uncover in a company with a large external web presence.

Once inside, the adversary immediately moves on to execution of a credential theft tool such as Mimikatz (repacked to avoid AV detection). If they are lucky to have caught an administrator who might be logged into that web server at the time, they will have gained domain administrator credentials and can now roam your network at will via ‘net use’ and ‘wmic’ commands executed through the webshell terminal.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)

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
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - +11 more groups

## Related Groups
- None

## Operations
- {'date': '2014-03', 'activity': 'Operation “Poisoned Hurricane”\nhttps://www.fireeye.com/blog/threat-research/2014/08/operation-poisoned-hurricane.html'}

## Countries
- China

## Sectors
- Technology
- Telecommunications

## References
- https://www.crowdstrike.com/blog/cyber-deterrence-in-action-a-story-of-one-long-hurricane-panda-campaign/

## Graph Relationships
- USES -> tool: `china-chopper`
- USES -> tool: `mimikatz`
- RELATED_TO -> operation: `date-2014-03-activity-operation-poisoned-hurricane-nhttps-www-fireeye-com-blog-thre-72d512151af0`
- TARGETS -> sector: `technology`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

