# Gelup

## Aliases
- None

## Description
(Trend Micro) In the same June 20 campaign, we also found another apparently new, undisclosed malware, which we named “Gelup”. A custom packer was also used to pack some variants of this malware. Again, it uses the same packer that TA505 has been using.

The unpacked payload is written in C++ and basically works as a downloader for another malware. What makes Gelup different, however, is its obfuscation technique and UAC-bypassing function bymocking trusted directories (spoofing the file’s execution path in a trusted directory), abusing auto-elevated executables, and using the dynamic-link library (DLL) side-loading technique.

First, Gelup resolves most Windows application programming interfaces (APIs) by using the hash just before calling it —a common technique used by a lot of malware families. Second, the strings in Gelup’s code are decrypted at runtime.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://documents.trendmicro.com/assets/Tech-Brief-Latest-Spam-Campaigns-from-TA505-Now-Using-New-Malware-Tools-Gelup-and-FlowerPippi.pdf

## Graph Relationships
- None

## Used By Threat Actors (1)
- [TA505, Graceful Spider, Gold Evergreen](../actors/ta505-graceful-spider-gold-evergreen.md)
