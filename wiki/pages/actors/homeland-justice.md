# HomeLand Justice

## Aliases
- Karma
- Void Manticore
- Storm-0842
- Red Sandstorm
- Banished Kitten

## Description
(ClearSky) On September 23rd, 2022, the Federal Bureau of Investigation (FBI) and the Cybersecurity and Infrastructure Security Agency (CISA) jointly released an advisory analyzing a wave of cyber-attacks targeting the Government of Albania. The group, identifying as 'HomeLand Justice,' was attributed as an Iranian state threat actor.

Homeland Justice launched its first campaign on July 15th, 2022, targeting Albanian e-government systems right before a planned conference of Iranian opposition group Mojahedin-e Khalq (Persian:مجاهدین ِ خلق), also known as MEK - a well-known Iranian group seeking to replace the current regime in Iran. The conference was cancelled following the attack. In September 2022, the actor launched a second campaign targeting Albanian border crossings. On December 24th, 2023, the actor publicized the current campaign, described in this blog, targeting Albanian infrastructure and government organizations.

(Check Point) Void Manticore, linked to the Iranian Ministry of Intelligence and Security (MOIS), executes destructive wiping attacks alongside influence operations.
Operating under various online personas, notably Homeland Justice for Albania and Karma for Israel, Void Manticore targets different regions with tailored attacks.
Overlaps exist between Void Manticore and Scarred Manticore ({{OilRig, APT 34, Helix Kitten, Chrysene}}) targets, suggesting coordinated efforts and a systematic handoff of victims in MOIS.
Utilizing five distinct methods, including custom wipers for Windows and Linux, Void Manticore disrupts operations through file deletion and shared drive manipulation.

## Motivation
- Sabotage and destruction

## Known Tools
- [Plink](../tools/plink.md) (used by 6 threat actors)
- [BiBi Wiper](../tools/bibi-wiper.md) (used by 1 threat actors)
- [Cl Wiper](../tools/cl-wiper.md) (used by 1 threat actors)
- [No-Justice Wiper](../tools/no-justice-wiper.md) (used by 1 threat actors)
- [RevSocks](../tools/revsocks.md) (used by 1 threat actors)
- [W2K Res Kit](../tools/w2k-res-kit.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Plink](../tools/plink.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Gallium](../actors/gallium.md)
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
- **[BiBi Wiper](../tools/bibi-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Cl Wiper](../tools/cl-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[No-Justice Wiper](../tools/no-justice-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RevSocks](../tools/revsocks.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[W2K Res Kit](../tools/w2k-res-kit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023', 'activity': 'Unveiling Void Manticore: Structured Collaboration Between Espionage and Destruction in MOIS\nhttps://blog.checkpoint.com/research/unveiling-void-manticore-structured-collaboration-between-espionage-and-destruction-in-mois/\nhttps://research.checkpoint.com/2024/bad-karma-no-justice-void-manticore-destructive-activities-in-israel/'}
- {'date': '2024-01', 'activity': "Iran-linked hackers claim attack on Albania's Institute of Statistics\nhttps://therecord.media/iran-linked-hackers-claim-attack-on-albania-census-org"}

## Countries
- Iran

## Sectors
- None

## References
- https://www.clearskysec.com/wp-content/uploads/2024/01/No-Justice-Wiper.pdf
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-264a

## Graph Relationships
- USES -> tool: `bibi-wiper`
- USES -> tool: `cl-wiper`
- USES -> tool: `no-justice-wiper`
- USES -> tool: `plink`
- USES -> tool: `revsocks`
- USES -> tool: `w2k-res-kit`
- RELATED_TO -> operation: `date-2023-activity-unveiling-void-manticore-structured-collaboration-between-espion-39f32d53f788`
- RELATED_TO -> operation: `date-2024-01-activity-iran-linked-hackers-claim-attack-on-albania-s-institute-of-st-0e61f74bf1c1`
- OPERATES_IN -> country: `iran`

