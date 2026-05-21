# GCMAN

## Aliases
- None

## Description
(Kaspersky) The initial infection mechanism is handled by spear-phishing. A financial institution is targeted with e-mails carrying a malicious RAR archive. When the RAR archive is opened an executable is started instead of a Microsoft Word document, resulting in infection. The group also plants a cron script into the bank's server to generate financial transactions at the rate of $200 per minute.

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
- https://www.kaspersky.com/resource-center/threats/gcman
- https://securelist.com/apt-style-bank-robberies-increase-with-metel-gcman-and-carbanak-2-0-attacks/73638/

## Graph Relationships
- USES -> tool: `gcman`
- USES -> tool: `meterpreter`
- USES -> tool: `putty`
- USES -> tool: `vnc`
- USES -> tool: `malicious-rar-archives`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

## Used By Threat Actors (1)
- [GCMAN](../actors/gcman.md)
