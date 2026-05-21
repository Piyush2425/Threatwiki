# TeleBots

## Aliases
- None

## Description
(ESET) In the second half of 2016, ESET researchers identified a unique malicious toolset that was used in targeted cyberattacks against high-value targets in the Ukrainian financial sector. We believe that the main goal of attackers using these tools is cybersabotage. This blog post outlines the details about the campaign that we discovered.

We will refer to the gang behind the malware as TeleBots. However it’s important to say that these attackers, and the toolset used, share a number of similarities with the BlackEnergy group, which conducted attacks against the energy industry in Ukraine in December 2015 and January 2016. In fact, we think that the BlackEnergy group has evolved into the TeleBots group.

This group appears to be closely associated with, or evolved from, {{Sandworm Team, Iron Viking, Voodoo Bear}}.

## Motivation
- Sabotage and destruction

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [BlackEnergy](../tools/blackenergy.md) (used by 2 threat actors)
- [FakeTC](../tools/faketc.md) (used by 2 threat actors)
- [KillDisk](../tools/killdisk.md) (used by 2 threat actors)
- [BadRabbit](../tools/badrabbit.md) (used by 1 threat actors)
- [CredRaptor](../tools/credraptor.md) (used by 1 threat actors)
- [Exaramel](../tools/exaramel.md) (used by 1 threat actors)
- [Felixroot](../tools/felixroot.md) (used by 1 threat actors)
- [GreyEnergy](../tools/greyenergy.md) (used by 1 threat actors)
- [NotPetya](../tools/notpetya.md) (used by 1 threat actors)
- [TeleBot](../tools/telebot.md) (used by 1 threat actors)
- [TeleDoor](../tools/teledoor.md) (used by 1 threat actors)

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
- **[BlackEnergy](../tools/blackenergy.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
- **[FakeTC](../tools/faketc.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Potao Express](../actors/operation-potao-express.md)
- **[KillDisk](../tools/killdisk.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)
- **[BadRabbit](../tools/badrabbit.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CredRaptor](../tools/credraptor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Exaramel](../tools/exaramel.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Felixroot](../tools/felixroot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GreyEnergy](../tools/greyenergy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NotPetya](../tools/notpetya.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TeleBot](../tools/telebot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TeleDoor](../tools/teledoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016-12', 'activity': 'These recent ransomware KillDisk variants are not only able to target Windows systems, but also Linux machines, which is certainly something we don’t see every day. This may include not only Linux workstations but also servers, amplifying the damage potential.\nhttps://www.welivesecurity.com/2017/01/05/killdisk-now-targeting-linux-demands-250k-ransom-cant-decrypt/'}
- {'date': '2017-03', 'activity': 'In 2017, the TeleBots group didn’t stop their cyberattacks; in fact, they became more sophisticated. In the period between January and March 2017 the TeleBots attackers compromised a software company in Ukraine (not related to M.E. Doc), and, using VPN tunnels from there, gained access to the internal networks of several financial institutions.\nhttps://www.welivesecurity.com/2017/06/30/telebots-back-supply-chain-attacks-against-ukraine/'}
- {'date': '2017-05', 'activity': 'XData ransomware making rounds amid global WannaCryptor scare\nA week after the global outbreak of WannaCryptor, also known as WannaCry, another ransomware variant has been making the rounds.\nDetected by ESET as Win32/Filecoder.AESNI.C, and also known as Xdata ransomware, the threat has been most prevalent in Ukraine, with 96% of the total detections between May 17th and May 22th, and peaking on Friday, May 19th. ESET has protected its customers against this threat since May 18th.\nhttps://www.welivesecurity.com/2017/05/23/xdata-ransomware-making-rounds-amid-global-wannacryptor-scare/'}
- {'date': '2017-06', 'activity': "NotPetya ransomware\nhttps://www.welivesecurity.com/2017/06/27/new-ransomware-attack-hits-ukraine/\nThaiCERT's whitepaper:\nhttps://www.dropbox.com/s/hksfa7zzc17jgrq/Whitepaper Petya Ransomware.pdf?dl=0"}
- {'date': '2017-10', 'activity': "Bad Rabbit ransomware\nhttps://www.welivesecurity.com/2017/10/24/bad-rabbit-not-petya-back/\nThaiCERT's whitepaper:\nhttps://www.dropbox.com/s/tb8qmb98082p9e7/Whitepaper BadRabbit Ransomware.pdf?dl=0"}

## Countries
- Russia

## Sectors
- Financial
- Transportation
- Software companies

## References
- https://www.welivesecurity.com/2016/12/13/rise-telebots-analyzing-disruptive-killdisk-attacks/
- https://blog.trendmicro.com/trendlabs-security-intelligence/timeline-of-sandworm-attacks/

## Graph Relationships
- USES -> tool: `badrabbit`
- USES -> tool: `blackenergy`
- USES -> tool: `credraptor`
- USES -> tool: `exaramel`
- USES -> tool: `faketc`
- USES -> tool: `felixroot`
- USES -> tool: `greyenergy`
- USES -> tool: `killdisk`
- USES -> tool: `notpetya`
- USES -> tool: `telebot`
- USES -> tool: `teledoor`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2016-12-activity-these-recent-ransomware-killdisk-variants-are-not-only-able-t-a721160d152c`
- RELATED_TO -> operation: `date-2017-03-activity-in-2017-the-telebots-group-didn-t-stop-their-cyberattacks-in-97c4388dd3f2`
- RELATED_TO -> operation: `date-2017-05-activity-xdata-ransomware-making-rounds-amid-global-wannacryptor-scare-2cbfdaeb8d8a`
- RELATED_TO -> operation: `date-2017-06-activity-notpetya-ransomware-nhttps-www-welivesecurity-com-2017-06-27-de150dfc7d91`
- RELATED_TO -> operation: `date-2017-10-activity-bad-rabbit-ransomware-nhttps-www-welivesecurity-com-2017-10-2-c083435cd491`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `software-companies`
- OPERATES_IN -> country: `russia`

