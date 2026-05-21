# Gangnam Industrial Style

## Aliases
- None

## Description
(CyberX) Section 52, CyberX’s threat intelligence team, has uncovered an ongoing industrial cyberespionage campaign targeting hundreds of manufacturing and other industrial firms primarily located in South Korea.

The campaign steals passwords and documents which could be used in a number of ways, including stealing trade secrets and intellectual property, performing cyber reconnaissance for future attacks, and compromising industrial control networks for ransomware attacks.

For example, the attackers could be stealing proprietary information about industrial equipment designs so they can sell it to competitors and nation-states seeking to advance their competitive posture.

Also, credentials can provide attackers with remote RDP access to IoT/ICS networks, while plant schematics help adversaries understand plant layouts in order to facilitate attacks. Design information can also be used by cyberattackers to identify vulnerabilities in industrial control systems.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [MOVEit Freely](../tools/moveit-freely.md) (used by 1 threat actors)
- [NcFTPPut](../tools/ncftpput.md) (used by 1 threat actors)
- [Secure FTP Client](../tools/secure-ftp-client.md) (used by 1 threat actors)
- [Separ](../tools/separ.md) (used by 1 threat actors)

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
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[MOVEit Freely](../tools/moveit-freely.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NcFTPPut](../tools/ncftpput.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Secure FTP Client](../tools/secure-ftp-client.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Separ](../tools/separ.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Engineering
- Manufacturing

## References
- https://cyberx-labs.com/blog/gangnam-industrial-style-apt-campaign-targets-korean-industrial-companies/

## Graph Relationships
- USES -> tool: `lazagne`
- USES -> tool: `moveit-freely`
- USES -> tool: `ncftpput`
- USES -> tool: `secure-ftp-client`
- USES -> tool: `separ`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `manufacturing`
- OPERATES_IN -> country: `unknown`

