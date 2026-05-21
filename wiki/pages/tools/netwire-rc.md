# NetWire RC

## Aliases
- NetWire RAT
- NetWired RC
- NetWire
- NetWeird
- Recam

## Description
Netwire is a RAT, its functionality seems focused on password stealing and keylogging, but includes remote control capabilities as well.

Keylog files are stored on the infected machine in an obfuscated form. The algorithm is:

for i in range(0,num_read):
buffer[i] = ((buffer[i]-0x24)^0x9D)&0xFF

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
- http://researchcenter.paloaltonetworks.com/2014/08/new-release-decrypting-netwire-c2-traffic/
- https://www.circl.lu/pub/tr-23/
- https://www.fireeye.com/blog/threat-research/2017/09/apt33-insights-into-iranian-cyber-espionage.html
- http://blog.talosintelligence.com/2017/12/recam-redux-deconfusing-confuserex.html
- https://www.secureworks.com/blog/netwire-rat-steals-payment-card-data
- https://maskop9.wordpress.com/2019/01/30/analysis-of-netwiredrc-trojan/
- https://yoroi.company/research/new-cyber-operation-targets-italy-digging-into-the-netwire-attack-chain/
- https://blog.talosintelligence.com/2022/01/nanocore-netwire-and-asyncrat-spreading.html

## Graph Relationships
- None

## Used By Threat Actors (7)
- [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
- [Gorgon Group](../actors/gorgon-group.md)
- [OPERA1ER](../actors/opera1er.md)
- [Operation Armor Piercer](../actors/operation-armor-piercer.md)
- [PassCV](../actors/passcv.md)
- [RATicate](../actors/raticate.md)
- [TA2541](../actors/ta2541.md)
