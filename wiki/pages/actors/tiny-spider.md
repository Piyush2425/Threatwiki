# Tiny Spider

## Aliases
- None

## Description
(ForcePoint) It all starts with the delivery of a small loader called TinyLoader, an obfuscated executable withsimple–yet powerful –downloader functionality. Upon execution, it will first brute force its own decryption key (a 32-bit value, meaning this takes a fraction of second on modern PCs) before using this to decrypt the main program code.

The core functionality of the decrypted code is communication with a set of hardcoded C2 servers by IP and port. If the C2 is active, it will provide what is effectively a piece of shellcode, encrypted by another 32-bit constant. This shellcode is not ‘fire and forget’: it instead sees the loader establish a semi-interactive two-way communication with the C2. Note that the earliest traits and mentions of TinyLoader go back to as far as 2015.

## Motivation
- Financial crime

## Known Tools
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [TinyLoader](../tools/tinyloader.md) (used by 2 threat actors)
- [PinkKite](../tools/pinkkite.md) (used by 1 threat actors)
- [TinyPOS](../tools/tinypos.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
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
- **[TinyLoader](../tools/tinyloader.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA530](../actors/ta530.md)
- **[PinkKite](../tools/pinkkite.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TinyPOS](../tools/tinypos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017', 'activity': 'A new family of point-of-sale malware, dubbed PinkKite, has been identified by researchers who say the malware is tiny in size, but can delivered a hefty blow to POS endpoints.\nhttps://threatpost.com/new-pos-malware-pinkkite-takes-flight/130428/'}

## Countries
- [Unknown]

## Sectors
- Retail

## References
- https://www.forcepoint.com/sites/default/files/resources/files/report-tinypos-analysis-en.pdf

## Graph Relationships
- USES -> tool: `pinkkite`
- USES -> tool: `psexec`
- USES -> tool: `tinypos`
- USES -> tool: `tinyloader`
- RELATED_TO -> operation: `date-2017-activity-a-new-family-of-point-of-sale-malware-dubbed-pinkkite-has-been-i-b7a11242bef9`
- TARGETS -> sector: `retail`
- OPERATES_IN -> country: `unknown`

