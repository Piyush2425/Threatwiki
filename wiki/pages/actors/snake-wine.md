# Snake Wine

## Aliases
- None

## Description
(Cylance) While investigating some of the smaller name servers that {{Sofacy, APT 28, Fancy Bear, Sednit}} routinely use to host their infrastructure, Cylance discovered another prolonged campaign that appeared to exclusively target Japanese companies and individuals that began around August 2016. The later registration style was eerily close to previously registered APT28 domains, however, the malware used in the attacks did not seem to line up at all. During the course of our investigation, JPCERT published this analysis of one of the group’s backdoors. Cylance tracks this threat group internally as ‘Snake Wine’.

The Snake Wine group has proven to be highly adaptable and has continued to adopt new tactics in order to establish footholds inside victim environments. The exclusive interest in Japanese government, education, and commerce will likely continue into the future as the group is just starting to build and utilize their existing current attack infrastructure.

## Motivation
- Information theft and espionage

## Known Tools
- [ChChes](../tools/chches.md) (used by 2 threat actors)
- [Tofu Backdoor](../tools/tofu-backdoor.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ChChes](../tools/chches.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[Tofu Backdoor](../tools/tofu-backdoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Education
- Government
- Commerce

## References
- https://threatvector.cylance.com/en_us/home/the-deception-project-a-new-japanese-centric-threat.html
- https://www.jpcert.or.jp/magazine/acreport-ChChes.html

## Graph Relationships
- USES -> tool: `chches`
- USES -> tool: `tofu-backdoor`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `commerce`
- OPERATES_IN -> country: `china`

