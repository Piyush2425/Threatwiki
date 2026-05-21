# PyXie

## Aliases
- PyXie RAT

## Description
(BlackBerry) PyXie has been deployed in an ongoing campaign that targets a wide range of industries. It has been seen in conjunction with {{Cobalt Strike}} beacons as well as a downloader that has similarities to the {{Shifu}} banking Trojan. Analysts have observed evidence of the threat actors attempting to deliver ransomware to the healthcare and education industries with PyXie.

Key highlights of the PyXie campaign include:
• Legitimate LogMeIn and Google binaries used to sideload payloads.
• A Trojanized Tetris app to load and execute Cobalt Strike stagers from internal network shares.
• Use of a downloader with similarities to Shifu named 'Cobalt Mode'.
• Use of {{SharpHound}} to collect active directory information from victims.
• A custom compiled Python interpreter that uses scrambled opcodes to hinder analysis.
• Use of a modified RC4 algorithm to encrypt payloads with a unique key per infected host.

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
- https://blogs.blackberry.com/en/2019/12/meet-pyxie-a-nefarious-new-python-rat

## Graph Relationships
- None

## Used By Threat Actors (1)
- [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
