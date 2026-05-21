# GCMAN

## Aliases
- G0036

## Description
(Kaspersky) A second group, which we call GCMAN because the malware is based on code compiled on the GCC compiler, emerged recently using similar techniques to the {{Corkow, Metel}} Group to infect banking institutions and attempt to transfer money to e-currency services.

The initial infection mechanism is handled by spear-phishing financial institution targets with e-mails carrying a malicious RAR archive to. Upon opening the RAR archive, an executable is started instead of a Microsoft Word document, resulting in infection.

Once inside the network, the GCMAN group uses legitimate and penetration testing tools such as Putty, VNC, and Meterpreter for lateral movement. Our investigation revealed an attack where the group then planted a cron script into bank’s server, sending financial transactions at the rate of $200 per minute. A time-based scheduler was invoking the script every minute to post new transactions directly to upstream payment processing system. This allowed the group to transfer money to multiple e-currency services without these transactions being reported to any system inside the bank.

## Motivation
- Financial crime

## Known Tools
- [Meterpreter](../tools/meterpreter.md) (used by 10 threat actors)
- [PuTTY](../tools/putty.md) (used by 2 threat actors)
- [GCMAN](../tools/gcman.md) (used by 1 threat actors)
- [malicious-rar-archives](../tools/malicious-rar-archives.md) (used by 1 threat actors)
- [VNC](../tools/vnc.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Meterpreter](../tools/meterpreter.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [FIN7](../actors/fin7.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [Tomiris](../actors/tomiris.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[PuTTY](../tools/putty.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
- **[GCMAN](../tools/gcman.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[malicious-rar-archives](../tools/malicious-rar-archives.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VNC](../tools/vnc.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Financial

## References
- https://securelist.com/apt-style-bank-robberies-increase-with-metel-gcman-and-carbanak-2-0-attacks/73638/

## Graph Relationships
- USES -> tool: `gcman`
- USES -> tool: `meterpreter`
- USES -> tool: `putty`
- USES -> tool: `vnc`
- USES -> tool: `malicious-rar-archives`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

