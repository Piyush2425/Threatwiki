# PowerPool

## Aliases
- None

## Description
(ESET) On August 27, 2018, a so-called zero-day vulnerability affecting Microsoft Windows was published on GitHub and publicized via a rather acerbic tweet.

It seems obvious that this was not part of a coordinated vulnerability disclosure and there was no patch at the time this tweet (since deleted) was published to fix the vulnerability.

It affects Microsoft Windows OSes from Windows 7 to Windows 10, and in particular the Advanced Local Procedure Call (ALPC) function, and allows a Local Privilege Escalation (LPE). LPE allows an executable or process to escalate privileges. In that specific case, it allows an executable launched by a restricted user to gain administrative rights.

The tweet linked to a GitHub repository that contains Proof-of-Concept code for the exploit. Not only was a compiled version released – the source code was also. Consequently, anyone can modify and recompile the exploit, in order to “improve it”, evade detection, or even incorporate it into their code.

As one could have predicted, it took only two days before we first identified the use of this exploit in a malicious campaign from a group we have dubbed PowerPool. This group has a small number of victims and according to both our telemetry and uploads to VirusTotal (we only considered manual uploads from the web interface), the targeted countries include Chile, Germany, India, the Philippines, Poland, Russia, the United Kingdom, the United States and Ukraine.

## Motivation
- Information theft and espionage

## Known Tools
- [PowerSploit](../tools/powersploit.md) (used by 11 threat actors)
- [SMBExec](../tools/smbexec.md) (used by 5 threat actors)
- [Quarks PwDump](../tools/quarks-pwdump.md) (used by 4 threat actors)
- [ALPC Local PrivEsc](../tools/alpc-local-privesc.md) (used by 1 threat actors)
- [FireMaster](../tools/firemaster.md) (used by 1 threat actors)
- [PowerDump](../tools/powerdump.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[PowerSploit](../tools/powersploit.md)**: used by **11** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dark Pink](../actors/dark-pink.md)
  - [FIN13](../actors/fin13.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - +2 more groups
- **[SMBExec](../tools/smbexec.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - [Sofacy, APT 28, Fancy Bear, Sednit](../actors/sofacy-apt-28-fancy-bear-sednit.md)
- **[Quarks PwDump](../tools/quarks-pwdump.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Naikon, Lotus Panda](../actors/naikon-lotus-panda.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[ALPC Local PrivEsc](../tools/alpc-local-privesc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[FireMaster](../tools/firemaster.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PowerDump](../tools/powerdump.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://www.welivesecurity.com/2018/09/05/powerpool-malware-exploits-zero-day-vulnerability/

## Graph Relationships
- USES -> tool: `alpc-local-privesc`
- USES -> tool: `firemaster`
- USES -> tool: `powerdump`
- USES -> tool: `powersploit`
- USES -> tool: `quarks-pwdump`
- USES -> tool: `smbexec`
- OPERATES_IN -> country: `unknown`

