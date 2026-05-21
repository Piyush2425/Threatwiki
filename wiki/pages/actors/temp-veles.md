# TEMP.Veles

## Aliases
- Xenotime
- ATK 91
- G0088

## Description
TEMP.Veles is a Russia-based threat group that has targeted critical infrastructure. The group has been observed utilizing TRITON, a malware framework designed to manipulate industrial safety systems.

## Motivation
- Sabotage and destruction

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [Cryptcat](../tools/cryptcat.md) (used by 1 threat actors)
- [NetExec](../tools/netexec.md) (used by 1 threat actors)
- [SecHack](../tools/sechack.md) (used by 1 threat actors)
- [Triton](../tools/triton.md) (used by 1 threat actors)
- [Wii](../tools/wii.md) (used by 1 threat actors)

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
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - +22 more groups
- **[Cryptcat](../tools/cryptcat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NetExec](../tools/netexec.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SecHack](../tools/sechack.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Triton](../tools/triton.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Wii](../tools/wii.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014', 'activity': 'TRISIS malware\nhttps://dragos.com/resource/trisis-analyzing-safety-system-targeting-malware/'}
- {'date': '2017', 'activity': 'TRITON malware\nhttps://www.fireeye.com/blog/threat-research/2017/12/attackers-deploy-new-ics-attack-framework-triton.html\nhttps://www.fireeye.com/blog/threat-research/2018/10/triton-attribution-russian-government-owned-lab-most-likely-built-tools.html'}
- {'date': '2019-02', 'activity': 'The most dangerous threat to ICS has new targets in its sights. Dragos identified the Xenotime activity group expanded its targeting beyond oil and gas to the electric utility sector. This expansion to a new vertical illustrates a trend that will likely continue for other ICS-targeting adversaries.\nhttps://dragos.com/blog/industry-news/threat-proliferation-in-ics-cybersecurity-xenotime-now-targeting-electric-sector-in-addition-to-oil-and-gas/'}

## Countries
- Russia

## Sectors
- Critical infrastructure
- Energy
- Manufacturing
- Oil and gas

## References
- https://dragos.com/resource/xenotime/
- https://www.fireeye.com/blog/threat-research/2019/04/triton-actor-ttp-profile-custom-attack-tools-detections.html
- https://ics-cert.us-cert.gov/sites/default/files/documents/MAR-17-352-01%20HatMan%E2%80%94Safety%20System%20Targeted%20Malware_S508C.pdf
- https://www.cisa.gov/uscert/ncas/alerts/aa22-083a

## Graph Relationships
- USES -> tool: `cryptcat`
- USES -> tool: `mimikatz`
- USES -> tool: `netexec`
- USES -> tool: `psexec`
- USES -> tool: `sechack`
- USES -> tool: `triton`
- USES -> tool: `wii`
- RELATED_TO -> operation: `date-2014-activity-trisis-malware-nhttps-dragos-com-resource-trisis-analyzing-safet-e37a3e04ceec`
- RELATED_TO -> operation: `date-2017-activity-triton-malware-nhttps-www-fireeye-com-blog-threat-research-2017-42b7d05c4a0c`
- RELATED_TO -> operation: `date-2019-02-activity-the-most-dangerous-threat-to-ics-has-new-targets-in-its-sight-86942934a4ff`
- TARGETS -> sector: `critical-infrastructure`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `oil-and-gas`
- OPERATES_IN -> country: `russia`

