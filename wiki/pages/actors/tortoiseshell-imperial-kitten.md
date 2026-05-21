# Tortoiseshell, Imperial Kitten

## Aliases
- Tortoiseshell
- Imperial Kitten
- TA456
- Curium
- Marcella Flores
- Houseblend
- Crimson Sandstorm
- Cuboid Sandstorm
- Yellow Liderc
- Devious Serpens
- Cobalt Fireside

## Description
(Symantec) A previously undocumented attack group is using both custom and off-the-shelf malware to target IT providers in Saudi Arabia in what appear to be supply chain attacks with the end goal of compromising the IT providers’ customers.

The group, which we are calling Tortoiseshell, has been active since at least July 2018. Symantec has identified a total of 11 organizations hit by the group, the majority of which are based in Saudi Arabia. In at least two organizations, evidence suggests that the attackers gained domain admin-level access.

Overlap has been found with Magic Hound’s {{Subgroup: TA455, Smoke Sandstorm}}.

## Motivation
- Information theft and espionage

## Known Tools
- [SysKit](../tools/syskit.md) (used by 2 threat actors)
- [get-logon-history.ps1](../tools/get-logon-history-ps1.md) (used by 1 threat actors)
- [IMAPLoader](../tools/imaploader.md) (used by 1 threat actors)
- [Infostealer](../tools/infostealer.md) (used by 1 threat actors)
- [LEMPO](../tools/lempo.md) (used by 1 threat actors)
- [liderc](../tools/liderc.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[SysKit](../tools/syskit.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Cutting Kitten, TG-2889](../actors/cutting-kitten-tg-2889.md)
- **[get-logon-history.ps1](../tools/get-logon-history-ps1.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IMAPLoader](../tools/imaploader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Infostealer](../tools/infostealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LEMPO](../tools/lempo.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[liderc](../tools/liderc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-09', 'activity': 'Cisco Talos recently discovered a threat actor attempting to take advantage of Americans who may be seeking a job, especially military veterans.\nhttps://blog.talosintelligence.com/2019/09/tortoiseshell-fake-veterans.html'}
- {'date': '2020-11', 'activity': 'I Knew You Were Trouble: TA456 Targets Defense Contractor with Alluring Social Media Persona\nhttps://www.proofpoint.com/us/blog/threat-insight/i-knew-you-were-trouble-ta456-targets-defense-contractor-alluring-social-media'}
- {'date': '2022', 'activity': 'Yellow Liderc ships its scripts and delivers IMAPLoader malware\nhttps://www.pwc.com/gx/en/issues/cybersecurity/cyber-threat-intelligence/yellow-liderc-ships-its-scripts-delivers-imaploader-malware.html'}
- {'date': '2023-05', 'activity': 'Operation “Fata Morgana”\nFata Morgana: Watering hole attack on shipping and logistics websites\nhttps://www.clearskysec.com/wp-content/uploads/2023/05/Fata-Morgana-Israeli-Websites-Infected-by-Iranian-Group-1.8.pdf'}
- {'date': '2023-10', 'activity': 'IMPERIAL KITTEN Deploys Novel Malware Families in Middle East-Focused Operations\nhttps://www.crowdstrike.com/blog/imperial-kitten-deploys-novel-malware-families/'}

## Countries
- Iran

## Sectors
- Aerospace
- Defense
- IT
- Shipping and Logistics
- Maritime and Shipbuilding

## References
- https://www.symantec.com/blogs/threat-intelligence/tortoiseshell-apt-supply-chain
- https://www.microsoft.com/en-us/security/blog/2024/02/14/staying-ahead-of-threat-actors-in-the-age-of-ai/

## Graph Relationships
- USES -> tool: `get-logon-history-ps1`
- USES -> tool: `imaploader`
- USES -> tool: `infostealer`
- USES -> tool: `lempo`
- USES -> tool: `liderc`
- USES -> tool: `syskit`
- RELATED_TO -> operation: `date-2019-09-activity-cisco-talos-recently-discovered-a-threat-actor-attempting-to-2b376b174206`
- RELATED_TO -> operation: `date-2020-11-activity-i-knew-you-were-trouble-ta456-targets-defense-contractor-with-0404bed12c07`
- RELATED_TO -> operation: `date-2022-activity-yellow-liderc-ships-its-scripts-and-delivers-imaploader-malware-ae2c61a3864a`
- RELATED_TO -> operation: `date-2023-05-activity-operation-fata-morgana-nfata-morgana-watering-hole-attack-on-b16427b0341d`
- RELATED_TO -> operation: `date-2023-10-activity-imperial-kitten-deploys-novel-malware-families-in-middle-east-bf6fe02ec5fd`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `it`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `maritime-and-shipbuilding`
- OPERATES_IN -> country: `iran`

